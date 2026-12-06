"""Read-only GitHub inventory for issue #39; requires an authenticated gh CLI.

Write each capture to a new directory. Compare captures before cutover; this
command never creates issues, changes labels, pushes refs or contacts the host.
"""

import argparse
import json
import subprocess
from datetime import UTC, datetime
from pathlib import Path

REPOSITORIES = {"source": "enkaypeter/quick-capture", "destination": "Mastek4Good/open-cms"}


def github_pages(repository, endpoint):
    result = subprocess.run(  # noqa: S603 -- fixed executable, arguments passed without a shell
        ["gh", "api", "--paginate", "--slurp", f"repos/{repository}/{endpoint}"],  # noqa: S607 -- gh must be on PATH
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def github(repository, endpoint):
    pages = github_pages(repository, endpoint)
    if isinstance(pages[0], list):
        return [item for page in pages for item in page]
    if len(pages) != 1:
        raise ValueError(f"Unexpected paginated object: {endpoint}")
    return pages[0]


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def capture(output):
    output.mkdir(parents=True, exist_ok=False)
    manifest = {"started_at": datetime.now(UTC).isoformat(), "repositories": REPOSITORIES}
    write_json(output / "manifest.json", manifest)
    for name, repository in REPOSITORIES.items():
        directory = output / name
        directory.mkdir()
        for endpoint in ("branches", "tags", "labels", "deployments"):
            write_json(
                directory / f"{endpoint}.json", github(repository, f"{endpoint}?per_page=100")
            )
        issues = github(repository, "issues?state=all&per_page=100")
        for issue in issues:
            issue["discussion"] = github(
                repository, f"issues/{issue['number']}/comments?per_page=100"
            )
            write_json(directory / f"issue-{issue['number']}.json", issue)
        pulls = github(repository, "pulls?state=all&per_page=100")
        for pull in pulls:
            number = pull["number"]
            if pull["state"] == "open":
                pull["reviews"] = github(repository, f"pulls/{number}/reviews?per_page=100")
                pull["review_comments"] = github(
                    repository, f"pulls/{number}/comments?per_page=100"
                )
                pull["commits"] = github(repository, f"pulls/{number}/commits?per_page=100")
                pull["files"] = github(repository, f"pulls/{number}/files?per_page=100")
                sha = pull["head"]["sha"]
                # The status endpoint paginates status records. Check runs have a
                # different envelope; flatten their check_runs arrays separately.
                pull["statuses"] = github(repository, f"commits/{sha}/statuses?per_page=100")
                pull["check_runs"] = [
                    run
                    for page in github_pages(repository, f"commits/{sha}/check-runs?per_page=100")
                    for run in page["check_runs"]
                ]
            write_json(directory / f"pull-{number}.json", pull)
    manifest["completed_at"] = datetime.now(UTC).isoformat()
    write_json(output / "manifest.json", manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New snapshot directory (must not exist)")
    capture(parser.parse_args().output)
