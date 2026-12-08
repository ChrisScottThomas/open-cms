from pathlib import Path

import yaml

from scripts.recurring_validation import reconcile

REPOSITORY = {"id": 123, "full_name": "fictional/validation"}


def run(run_id, *, event="push", attempt=1, conclusion="failure"):
    return {
        "id": run_id,
        "workflow_id": 42,
        "path": ".github/workflows/ci.yml",
        "event": event,
        "head_branch": "main",
        "head_repository": REPOSITORY,
        "status": "completed",
        "conclusion": conclusion,
        "run_attempt": attempt,
        "head_sha": "a" * 40,
    }


def job(job_id, *, step="Run Python tests", attempt=1):
    return {
        "id": job_id,
        "name": "Python tests",
        "conclusion": "failure",
        "run_attempt": attempt,
        "steps": [{"name": step, "number": 3, "conclusion": "failure"}],
    }


def event(source):
    return {"action": "completed", "repository": REPOSITORY, "workflow_run": source}


class GitHub:
    def __init__(self):
        self.runs = []
        self.jobs = {}
        self.issues = []
        self.comments = {}

    def workflow_runs(self, workflow_id):
        assert workflow_id == 42
        return self.runs

    def workflow_jobs(self, run_id, attempt=None):
        jobs = self.jobs[run_id]
        return [item for item in jobs if attempt is None or item["run_attempt"] == attempt]

    def issue_records(self):
        return self.issues

    def issue_comments(self, number):
        return self.comments.get(number, [])

    def create_issue(self, title, body):
        self.issues.append(
            {
                "number": len(self.issues) + 1,
                "title": title,
                "body": body,
                "labels": [{"name": "needs-triage"}],
                "user": {"login": "github-actions[bot]"},
            }
        )

    def comment(self, number, body):
        self.comments.setdefault(number, []).append(
            {"body": body, "user": {"login": "github-actions[bot]"}}
        )


def test_first_observation_uses_run_history_without_filing_an_issue():
    github = GitHub()
    github.jobs[10] = [job(100)]
    github.runs = [run(10)]

    reconcile(event(run(10)), github)

    assert github.issues == []


def test_two_runs_testing_the_same_revision_create_one_labelled_issue():
    github = GitHub()
    github.jobs = {10: [job(100)], 11: [job(110)]}
    github.runs = [run(11), run(10)]

    # Completions can reach the serialized writer in either order.
    for run_id in (11, 10, 11):
        reconcile(event(run(run_id)), github)

    (issue,) = github.issues
    assert issue["labels"] == [{"name": "needs-triage"}]
    assert "Python tests / Run Python tests" in issue["body"]
    assert "The validation check passes" in issue["body"]
    assert "https://github.com/fictional/validation/actions/runs/10/job/100" in issue["body"]
    assert "https://github.com/fictional/validation/actions/runs/11/job/110" in issue["body"]
    assert f"`{'a' * 40}`" in issue["body"]
    assert github.comments == {}


def test_ref_qualified_workflow_path_matches_the_same_workflow():
    github = GitHub()
    prior = {**run(10), "path": ".github/workflows/ci.yml@main"}
    current = run(11)
    github.jobs = {10: [job(100)], 11: [job(110)]}
    github.runs = [current, prior]

    reconcile(event(current), github)

    assert len(github.issues) == 1


def test_failed_attempts_of_one_run_count_once_and_survive_a_successful_retry():
    github = GitHub()
    github.jobs = {10: [job(100), job(101, attempt=2)], 11: [job(110)]}
    github.runs = [run(10, attempt=2)]

    reconcile(event(run(10)), github)
    reconcile(event(run(10, attempt=2)), github)
    assert github.issues == []

    github.runs = [run(11), run(10, attempt=3, conclusion="success")]
    reconcile(event(run(11)), github)

    assert len(github.issues) == 1


def test_later_runs_update_the_same_issue_once_even_after_manual_closure():
    github = GitHub()
    github.jobs = {10: [job(100)], 11: [job(110)], 12: [job(120), job(121, attempt=2)]}
    github.runs = [run(11), run(10)]
    reconcile(event(run(11)), github)
    github.issues[0]["state"] = "closed"

    # The existing finding still receives evidence after older runs expire.
    github.runs = []
    reconcile(event(run(12)), github)
    reconcile(event(run(12, attempt=2)), github)

    (issue,) = github.issues
    assert issue["state"] == "closed"
    (comment,) = github.comments[issue["number"]]
    assert "https://github.com/fictional/validation/actions/runs/12/job/120" in comment["body"]


def test_unrelated_failed_steps_do_not_establish_recurrence():
    github = GitHub()
    github.jobs = {10: [job(100, step="Set up uv")], 11: [job(110)]}
    github.runs = [run(11), run(10)]

    reconcile(event(run(11)), github)

    assert github.issues == []


def test_pr_dispatch_other_branch_and_fork_runs_are_ineligible_as_sources_and_history():
    github = GitHub()
    ineligible = [
        run(10, event="pull_request"),
        run(11, event="workflow_dispatch"),
        {**run(12), "head_branch": "contributor"},
        {**run(13), "head_repository": {"id": 456}},
        {**run(14), "path": ".github/workflows/other.yml"},
    ]
    for source in ineligible:
        # No API jobs exist for ineligible runs. Accessing their jobs fails.
        reconcile(event(source), github)
    github.jobs = {20: [job(200)]}
    github.runs = [run(20, event="schedule"), *ineligible]

    reconcile(event(run(20, event="schedule")), github)

    assert github.issues == []


def test_scheduled_runs_count_towards_the_same_failure_as_a_push():
    github = GitHub()
    github.jobs = {10: [job(100)], 11: [job(110)]}
    github.runs = [run(10), run(11, event="schedule")]

    reconcile(event(run(11, event="schedule")), github)

    assert len(github.issues) == 1


def test_issue_writer_serializes_overlapping_workflow_completions():
    # GitHub Actions owns the writer lock. Verify the workflow retains one
    # shared group and queues concurrent completions without evicting a writer.
    workflow_path = Path(__file__).parents[1] / ".github/workflows/recurring-validation.yml"
    workflow = yaml.safe_load(workflow_path.read_text())

    assert set(workflow["on"]) == {"workflow_run"}
    assert workflow["permissions"] == {}
    (writer,) = workflow["jobs"].values()
    assert writer["permissions"] == {
        "actions": "read",
        "contents": "read",
        "issues": "write",
    }
    assert writer["concurrency"] == {
        "group": "recurring-validation-issue-writer",
        "queue": "max",
    }
