"""Select and summarise the checks required by the PR validation workflow."""

import argparse
import json
import os
import sys
from collections.abc import Iterable
from pathlib import Path, PurePosixPath
from typing import Literal, TypedDict

Mode = Literal["docs", "full"]

ROOT_DOCS = {"README.md", "CONTRIBUTING.md", "GLOSSARY.md"}
DOC_IMAGE_SUFFIXES = {".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}

ALWAYS_REQUIRED = {
    "hygiene": "File hygiene",
    "secret-scan": "Secret scan",
    "commit-messages": "Conventional PR title",
}
FULL_REQUIRED = {
    "lockfile": "Lockfile up to date",
    "lint": "Lint & format",
    "test": "Tests (Python 3.13)",
    "browser": "Chromium at 375px",
    "codeql": "CodeQL (Python and JavaScript/TypeScript)",
}


class Check(TypedDict, total=False):
    result: str
    outputs: dict[str, str]


def is_documentation(path: str) -> bool:
    parts = PurePosixPath(path).parts
    suffix = PurePosixPath(path).suffix
    return (
        path in ROOT_DOCS
        or (parts[:1] == ("docs",) and suffix == ".md")
        or (parts[:2] == ("docs", "images") and suffix in DOC_IMAGE_SUFFIXES)
    )


def classify_paths(paths: Iterable[str]) -> Mode:
    changed = list(paths)
    return "docs" if changed and all(map(is_documentation, changed)) else "full"


def evaluate_checks(checks: dict[str, Check]) -> tuple[str, bool]:
    classification = checks.get("classify", {})
    mode = classification.get("outputs", {}).get("mode")
    classified = classification.get("result") == "success" and mode in ("docs", "full")
    docs_only = classified and mode == "docs"
    if not classified:
        heading = "classification failed"
        reason = "Could not classify the changed paths. PR validation failed."
    elif docs_only:
        heading = "documentation only"
        reason = "Every changed path is on the documentation allowlist."
    else:
        heading = "full"
        reason = "At least one path is outside the documentation allowlist, or the diff is empty."
    lines = [
        f"### PR validation: {heading}",
        "",
        reason,
        "",
        "| Check | Result |",
        "| --- | --- |",
    ]
    passed = classified
    for job, name in ALWAYS_REQUIRED.items():
        result = checks.get(job, {}).get("result", "missing")
        lines.append(f"| {name} | {result} |")
        passed &= result == "success"

    if not classified:
        for name in ("Documentation tests and links", *FULL_REQUIRED.values(), "Dependency audit"):
            lines.append(f"| {name} | applicability undetermined |")
        return "\n".join(lines) + "\n", False

    if docs_only:
        result = checks.get("documentation", {}).get("result", "missing")
        lines.append(f"| Documentation tests and links | {result} |")
        passed &= result == "success"
    else:
        lines.append("| Documentation tests and links | included in the Python tests |")

    for job, name in FULL_REQUIRED.items():
        result = "not applicable" if docs_only else checks.get(job, {}).get("result", "missing")
        lines.append(f"| {name} | {result} |")
        passed &= docs_only or result == "success"

    audit = checks.get("dependency-audit", {})
    audit_result = audit.get("outputs", {}).get("audit-outcome") or audit.get("result", "missing")
    audit_status = "not applicable" if docs_only else f"{audit_result} (report-only)"
    lines.append(f"| Dependency audit | {audit_status} |")
    return "\n".join(lines) + "\n", passed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("classify", "report"))
    if parser.parse_args().command == "classify":
        paths = sys.stdin.buffer.read().decode(errors="surrogateescape").split("\0")
        print(f"mode={classify_paths(path for path in paths if path)}")
        return 0

    summary, passed = evaluate_checks(json.loads(os.environ["CHECK_RESULTS"]))
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as output:
        output.write(summary)
    print(summary, end="")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
