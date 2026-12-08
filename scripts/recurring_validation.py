"""File recurring validation failures from trusted GitHub Actions metadata."""

import hashlib
import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlencode

WORKFLOW_PATHS = {
    ".github/workflows/ci.yml",
    ".github/workflows/browser-tests.yml",
    ".github/workflows/security.yml",
}
BOT = "github-actions[bot]"


def is_eligible(run, repository_id):
    return (
        workflow_path(run) in WORKFLOW_PATHS
        and run["event"] in {"push", "schedule"}
        and run["head_branch"] == "main"
        and (run.get("head_repository") or {}).get("id") == repository_id
        and run["status"] == "completed"
    )


def workflow_path(run):
    # GitHub may include a ref suffix in workflow run metadata.
    return run["path"].partition("@")[0]


@dataclass(frozen=True)
class Failure:
    workflow: str
    job: str
    step: str | None

    @property
    def marker(self):
        data = json.dumps([self.workflow, self.job, self.step]).encode()
        return f"<!-- recurring-validation:{hashlib.sha256(data).hexdigest()} -->"

    @property
    def scenario(self):
        if self.step is None:
            return self.job
        return f"{self.job} / {self.step}"


@dataclass(frozen=True)
class Observation:
    run_id: int
    job_id: int
    revision: str

    @property
    def marker(self):
        return f"<!-- validation-run:{self.run_id} -->"

    def describe(self, repository):
        link = f"https://github.com/{repository}/actions/runs/{self.run_id}/job/{self.job_id}"
        return f"- [Failed check]({link}) on revision `{self.revision}`. {self.marker}"


def failures(run, jobs):
    for job in jobs:
        if job["conclusion"] != "failure":
            continue
        failed_steps = [
            step for step in (job.get("steps") or []) if step["conclusion"] == "failure"
        ]
        step = min(failed_steps, key=lambda item: item["number"])["name"] if failed_steps else None
        yield (
            Failure(workflow_path(run), job["name"], step),
            Observation(run["id"], job["id"], run["head_sha"]),
        )


def previous_observations(run, repository_id, current, github):
    missing = set(current)
    for other in github.workflow_runs(run["workflow_id"]):
        if other["id"] == run["id"] or not is_eligible(other, repository_id):
            continue
        # Successful first attempts have no prior failure to recover. Retry
        # histories may still contain a failed job after a later green attempt.
        if other["conclusion"] != "failure" and other["run_attempt"] == 1:
            continue
        for failure, observation in failures(other, github.workflow_jobs(other["id"])):
            if failure in missing:
                missing.remove(failure)
                yield failure, observation
        if not missing:
            return


def bot_wrote(record):
    return (record.get("user") or {}).get("login") == BOT


def reconcile(event, github):
    """Process one completion while the Actions queue holds the only writer slot."""
    run = event["workflow_run"]
    repository = event["repository"]
    if (
        event["action"] != "completed"
        or not is_eligible(run, repository["id"])
        or run["conclusion"] != "failure"
    ):
        return
    current = dict(failures(run, github.workflow_jobs(run["id"], run["run_attempt"])))
    if not current:
        return
    repository_name = repository["full_name"]
    for issue in github.issue_records():
        if not bot_wrote(issue) or "pull_request" in issue:
            continue
        body = issue["body"] or ""
        for failure in list(current):
            if failure.marker not in body.splitlines():
                continue
            observation = current.pop(failure)
            if observation.marker in body:
                continue
            number = issue["number"]
            if any(
                bot_wrote(comment) and observation.marker in comment["body"]
                for comment in github.issue_comments(number)
            ):
                continue
            github.comment(number, f"Recurring failure\n\n{observation.describe(repository_name)}")

    if not current:
        return
    for failure, earlier in previous_observations(run, repository["id"], current, github):
        scenario = failure.scenario
        body = (
            f"{failure.marker}\n\n"
            f"**Failed scenario**\n\n{scenario} in `{failure.workflow}`.\n\n"
            "**Expected result**\n\nThe validation check passes.\n\n"
            "**Evidence from two workflow runs**\n\n"
            f"{earlier.describe(repository_name)}\n{current[failure].describe(repository_name)}"
        )
        github.create_issue(f"Recurring validation failure: {scenario}"[:256], body)


class GitHub:
    """Read Actions metadata and write issues using the runner's GitHub token."""

    def __init__(self, repository):
        self.repository = f"repos/{repository}"
        self.gh = shutil.which("gh")
        if self.gh is None:
            raise RuntimeError("GitHub CLI is required")

    def api(self, endpoint, *flags, data=None):
        # GitHub CLI gets the API arguments directly, without shell evaluation.
        result = subprocess.run(  # noqa: S603
            [self.gh, "api", f"{self.repository}/{endpoint}", *flags],
            input=json.dumps(data) if data is not None else None,
            stdout=subprocess.PIPE,
            text=True,
            check=True,
            timeout=60,
        )
        return json.loads(result.stdout)

    def pages(self, endpoint):
        return self.api(endpoint, "--paginate", "--slurp")

    def workflow_runs(self, workflow_id):
        query = urlencode({"branch": "main", "status": "completed", "per_page": 100})
        for page in self.pages(f"actions/workflows/{workflow_id}/runs?{query}"):
            yield from page["workflow_runs"]

    def workflow_jobs(self, run_id, attempt=None):
        if attempt is None:
            endpoint = f"actions/runs/{run_id}/jobs?filter=all&per_page=100"
        else:
            endpoint = f"actions/runs/{run_id}/attempts/{attempt}/jobs?per_page=100"
        for page in self.pages(endpoint):
            yield from page["jobs"]

    def issue_records(self):
        query = urlencode({"creator": BOT, "state": "all", "per_page": 100})
        for page in self.pages(f"issues?{query}"):
            yield from page

    def issue_comments(self, number):
        for page in self.pages(f"issues/{number}/comments?per_page=100"):
            yield from page

    def create_issue(self, title, body):
        self.api(
            "issues",
            "--method",
            "POST",
            "--input",
            "-",
            data={"title": title, "body": body, "labels": ["needs-triage"]},
        )

    def comment(self, number, body):
        self.api(
            f"issues/{number}/comments", "--method", "POST", "--input", "-", data={"body": body}
        )


if __name__ == "__main__":
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    repository = os.environ["GITHUB_REPOSITORY"]
    if event["repository"]["full_name"] != repository:
        raise RuntimeError("Source event repository does not match the reporting repository")
    reconcile(event, GitHub(repository))
