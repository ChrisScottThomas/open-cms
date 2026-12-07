import pytest

from scripts.pr_validation import classify_paths, evaluate_checks


@pytest.mark.parametrize(
    ("changed", "expected"),
    [
        (["README.md", "docs/adrs/015-example.md", "docs/images/example.png"], "docs"),
        (["README.md", "app/services/example.py"], "full"),
        (["docs/archive/example.bin"], "full"),
        ([".github/workflows/ci.yml"], "full"),
        (["docs/old-name.md", "scripts/new-name.md"], "full"),
        ([], "full"),
    ],
)
def test_select_checks_for_changed_paths(changed, expected):
    assert classify_paths(changed) == expected


def results(mode):
    required = {
        "hygiene",
        "commit-messages",
        "secret-scan",
        "documentation",
        "lockfile",
        "lint",
        "test",
        "browser",
        "codeql",
        "dependency-audit",
    }
    if mode == "docs":
        required -= {"lockfile", "lint", "test", "browser", "codeql", "dependency-audit"}
    outcomes = {job: {"result": "success"} for job in required}
    outcomes["classify"] = {"result": "success", "outputs": {"mode": mode}}
    return outcomes


@pytest.mark.parametrize("mode", ["docs", "full"])
def test_only_applicable_jobs_are_required(mode):
    summary, passed = evaluate_checks(results(mode))
    assert passed
    assert "Chromium at 375px" in summary
    audit_status = "not applicable" if mode == "docs" else "success"
    assert f"| Dependency audit | {audit_status} |" in summary
    assert ("not applicable" in summary) == (mode == "docs")


@pytest.mark.parametrize("result", ["failure", "cancelled", "skipped", None])
def test_any_non_successful_applicable_job_blocks_validation(result):
    needs = results("full")
    if result is None:
        del needs["browser"]
    else:
        needs["browser"]["result"] = result
    assert not evaluate_checks(needs)[1]


def test_failed_classification_blocks_validation():
    needs = results("docs")
    needs["classify"] = {"result": "failure"}
    summary, passed = evaluate_checks(needs)
    assert not passed
    assert "Could not classify" in summary
    assert "| File hygiene | success |" in summary
    assert "| Chromium at 375px | applicability undetermined |" in summary


@pytest.mark.parametrize("result", ["failure", "cancelled", "skipped", None])
def test_unsuccessful_dependency_audit_blocks_full_validation(result):
    needs = results("full")
    if result is None:
        del needs["dependency-audit"]
    else:
        needs["dependency-audit"]["result"] = result

    summary, passed = evaluate_checks(needs)

    assert not passed
    assert f"| Dependency audit | {result or 'missing'} |" in summary
