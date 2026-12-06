"""Exercise migration CLIs at the GitHub transport and real Git-history seams."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GIT = shutil.which("git")


def command(arguments, cwd, env=None):
    return subprocess.run(  # noqa: S603 -- explicit argv; test-local executables and Git
        arguments, cwd=cwd, env=env, capture_output=True, text=True, check=False
    )


@pytest.fixture
def migration(tmp_path):
    repository = tmp_path / "repository"
    repository.mkdir()
    assert command([GIT, "init", "-q"], repository).returncode == 0
    assert (
        command(
            [
                GIT,
                "-c",
                "user.name=Fictional",
                "-c",
                "user.email=fictional@example.test",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "--allow-empty",
                "-qm",
                "initial",
            ],
            repository,
        ).returncode
        == 0
    )
    sha = command([GIT, "rev-parse", "HEAD"], repository).stdout.strip()
    responses = {}
    for side, name in (
        ("source", "enkaypeter/quick-capture"),
        ("destination", "Mastek4Good/open-cms"),
    ):
        prefix = f"repos/{name}/"
        issue = {
            "number": 1,
            "title": "SOTS-01: Check contributions",
            "body": "Run the checks",
            "html_url": f"https://github.com/{name}/issues/1",
            "state": "open",
        }
        responses[prefix + "issues?state=all&per_page=100"] = [[issue]]
        responses[prefix + "issues/1/comments?per_page=100"] = [
            [{"html_url": issue["html_url"] + "#claim"}]
        ]
        responses[prefix + "branches?per_page=100"] = [[{"name": "main", "commit": {"sha": sha}}]]
        responses[prefix + "tags?per_page=100"] = [[{"name": "v1", "commit": {"sha": sha}}]]
        responses[prefix + "labels?per_page=100"] = [[]]
        responses[prefix + "deployments?per_page=100"] = [[]]
        responses[prefix + "pulls?state=all&per_page=100"] = [[]]
        for kind, name in (("heads", "main"), ("tags", "v1")):
            assert (
                command(
                    [GIT, "update-ref", f"refs/migration/issue-39/{side}/{kind}/{name}", sha],
                    repository,
                ).returncode
                == 0
            )
    source = "repos/enkaypeter/quick-capture/"
    responses[source + "issues?state=all&per_page=100"].append(
        [
            {
                "number": 2,
                "title": "SOTS 26: Missing requirement",
                "body": "Preserve this",
                "html_url": "https://github.com/enkaypeter/quick-capture/issues/2",
                "state": "open",
            }
        ]
    )
    responses[source + "issues/2/comments?per_page=100"] = [[]]
    responses[source + "pulls?state=all&per_page=100"] = [
        [
            {
                "number": 3,
                "title": "Unfinished contribution",
                "state": "open",
                "draft": True,
                "merged_at": None,
                "html_url": "https://github.com/enkaypeter/quick-capture/pull/3",
                "head": {"sha": sha, "label": "fictional:work"},
                "base": {"sha": sha},
            }
        ]
    ]
    for endpoint in ("reviews", "comments", "commits", "files"):
        responses[source + f"pulls/3/{endpoint}?per_page=100"] = [[]]
    responses[source + f"commits/{sha}/statuses?per_page=100"] = [[]]
    responses[source + f"commits/{sha}/check-runs?per_page=100"] = [
        {"check_runs": [{"name": "first-page"}]},
        {"check_runs": [{"name": "second-page"}]},
    ]
    assert (
        command(
            [GIT, "update-ref", "refs/migration/issue-39/source/pulls/3", sha], repository
        ).returncode
        == 0
    )
    transport = tmp_path / "responses.json"
    transport.write_text(json.dumps(responses))
    executable = tmp_path / "gh"
    executable.write_text(
        f"#!{sys.executable}\nimport json, os, sys\n"
        "data = json.load(open(os.environ['MIGRATION_TEST_RESPONSES']))\n"
        "print(json.dumps(data[sys.argv[-1]]))\n"
    )
    executable.chmod(0o700)
    env = dict(
        os.environ,
        PATH=str(tmp_path) + os.pathsep + os.environ["PATH"],
        PYTHONPATH=str(ROOT),
        MIGRATION_TEST_RESPONSES=str(transport),
    )
    inventory = tmp_path / "inventory"
    result = command(
        [sys.executable, "-m", "scripts.migration_inventory", str(inventory)], repository, env
    )
    assert result.returncode == 0, result.stderr
    return repository, env, inventory, sha


def rehearse(migration, output):
    repository, env, inventory, sha = migration
    return command(
        [
            sys.executable,
            "-m",
            "scripts.migration_rehearsal",
            str(inventory),
            str(output),
            "--baseline",
            sha,
        ],
        repository,
        env,
    )


def test_capture_and_recovery_preserve_paginated_work_and_draft_heads(migration, tmp_path):
    output = tmp_path / "report"
    result = rehearse(migration, output)
    assert result.returncode == 0, result.stderr
    report = json.loads((output / "mapping.json").read_text())
    issues = {item["sots"]: item for item in report["issues"]}
    assert issues[1]["destination"] == "https://github.com/Mastek4Good/open-cms/issues/1"
    assert issues[26]["destination"] is None
    assert report["pulls"][0]["draft"] is True
    assert report["pulls"][0]["original_head"] == migration[3]
    pull = json.loads((migration[2] / "source/pull-3.json").read_text())
    assert [run["name"] for run in pull["check_runs"]] == ["first-page", "second-page"]


def test_repeat_capture_refuses_to_overwrite_previous_evidence(migration):
    repository, env, inventory, _ = migration
    original = (inventory / "manifest.json").read_bytes()
    result = command(
        [sys.executable, "-m", "scripts.migration_inventory", str(inventory)], repository, env
    )
    assert result.returncode != 0
    assert (inventory / "manifest.json").read_bytes() == original


def test_incomplete_inventory_cannot_produce_a_mapping(migration, tmp_path):
    manifest = migration[2] / "manifest.json"
    manifest.write_text("{}\n")
    output = tmp_path / "report"
    result = rehearse(migration, output)
    assert result.returncode != 0
    assert "Incomplete inventory" in result.stderr
    assert not (output / "mapping.json").exists()


def test_ambiguous_destination_match_cannot_produce_a_mapping(migration, tmp_path):
    directory = migration[2] / "destination"
    shutil.copyfile(directory / "issue-1.json", directory / "issue-99.json")
    output = tmp_path / "report"
    result = rehearse(migration, output)
    assert result.returncode != 0
    assert "Duplicate destination SOTS identifier" in result.stderr
    assert not (output / "mapping.json").exists()


def test_changed_recovery_ref_cannot_be_reported_as_preserved(migration, tmp_path):
    branches = migration[2] / "source/branches.json"
    branches.write_text(
        '[{"name": "main", "commit": {"sha": "0000000000000000000000000000000000000000"}}]\n'
    )
    output = tmp_path / "report"
    result = rehearse(migration, output)
    assert result.returncode != 0
    assert "Inventory/ref drift" in result.stderr
    assert not (output / "mapping.json").exists()
