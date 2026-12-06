"""Verify an inventory against retained Git refs and write a new rehearsal report.

Run in a disposable mirror containing refs/migration/issue-39. Git merge-tree
writes temporary objects, but does not change branches, the index or a checkout.
"""

import argparse
import json
import re
import subprocess
from pathlib import Path

from scripts.migration_inventory import write_json


def git(*arguments, allowed=(0,)):
    result = subprocess.run(  # noqa: S603 -- fixed executable, no shell
        ["git", *arguments],  # noqa: S607 -- git must be on PATH
        capture_output=True,
        text=True,
    )
    if result.returncode not in allowed:
        raise RuntimeError(result.stderr or result.stdout)
    return result


def sots(issue):
    match = re.search(r"SOTS[- ]0*(\d+)\b", issue["title"], re.IGNORECASE)
    return int(match[1]) if match else None


def read_records(directory, prefix):
    return [json.loads(path.read_text()) for path in sorted(directory.glob(f"{prefix}-*.json"))]


def main(inventory, output, baseline):
    manifest = json.loads((inventory / "manifest.json").read_text())
    if "completed_at" not in manifest:
        raise ValueError("Incomplete inventory; capture again into a new directory")
    output.mkdir(parents=True, exist_ok=False)
    baseline = git("rev-parse", "--verify", f"{baseline}^{{commit}}").stdout.strip()
    report = {"inventory": manifest, "baseline": baseline, "issues": [], "pulls": [], "refs": []}
    destination = [
        item
        for item in read_records(inventory / "destination", "issue")
        if not item.get("pull_request")
    ]
    for issue in read_records(inventory / "source", "issue"):
        if issue.get("pull_request"):
            continue
        identifier = sots(issue)
        matches = [item for item in destination if identifier and sots(item) == identifier]
        if len(matches) > 1:
            raise ValueError(f"Duplicate destination SOTS identifier: {identifier}")
        target = matches[0] if matches else None
        report["issues"].append(
            {
                "sots": identifier,
                "source": issue["html_url"],
                "source_state": issue["state"],
                "title": issue["title"],
                "destination": target["html_url"] if target else None,
                "destination_state": target["state"] if target else None,
                "body_identical": target is not None and issue["body"] == target["body"],
                "discussion_links": [comment["html_url"] for comment in issue["discussion"]],
                "disposition": "reuse; reconcile at cutover"
                if target
                else "create with attribution",
            }
        )
    for side in ("source", "destination"):
        directory = inventory / side
        for kind in ("branches", "tags"):
            for item in json.loads((directory / f"{kind}.json").read_text()):
                namespace = "heads" if kind == "branches" else "tags"
                ref = f"refs/migration/issue-39/{side}/{namespace}/{item['name']}"
                actual = git("rev-parse", f"{ref}^{{commit}}").stdout.strip()
                if actual != item["commit"]["sha"]:
                    raise ValueError(f"Inventory/ref drift: {ref}")
                report["refs"].append(
                    {
                        "ref": ref,
                        "sha": actual,
                        "ancestor_of_baseline": git(
                            "merge-base", "--is-ancestor", actual, baseline, allowed=(0, 1)
                        ).returncode
                        == 0,
                    }
                )
        for pull in read_records(directory, "pull"):
            ref = f"refs/migration/issue-39/{side}/pulls/{pull['number']}"
            head = git("rev-parse", ref).stdout.strip()
            if head != pull["head"]["sha"]:
                raise ValueError(f"PR head drift: {ref}")
            preview = None
            if pull["state"] == "open":
                merge = git("merge-tree", "--write-tree", baseline, head, allowed=(0, 1))
                preview = {"clean": merge.returncode == 0, "output": merge.stdout}
            report["pulls"].append(
                {
                    "source": pull["html_url"],
                    "repository": side,
                    "state": pull["state"],
                    "merged_at": pull["merged_at"],
                    "draft": pull["draft"],
                    "title": pull["title"],
                    "original_head": head,
                    "original_branch": pull["head"]["label"],
                    "original_base": pull["base"]["sha"],
                    "recovery_ref": ref,
                    "replacement": None,
                    "preview": preview,
                    "disposition": "preserved; replacement pending review"
                    if pull["state"] == "open"
                    else "historical; original discussion retained",
                }
            )
    write_json(output / "mapping.json", report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("output", type=Path, help="New report directory")
    parser.add_argument("--baseline", required=True, help="Pinned reconciled baseline commit")
    args = parser.parse_args()
    main(args.inventory, args.output, args.baseline)
