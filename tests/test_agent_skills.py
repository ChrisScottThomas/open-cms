"""Check the contributor-facing project skill CLI without Node or a personal plugin cache."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def skill_checkout(tmp_path):
    for directory in (".agents", ".claude"):
        shutil.copytree(ROOT / directory, tmp_path / directory, symlinks=True)
    (tmp_path / "docs/agents").mkdir(parents=True)
    shutil.copyfile(
        ROOT / "docs/agents/mattpocock-release.json",
        tmp_path / "docs/agents/mattpocock-release.json",
    )
    for filename in ("skills-lock.json", "skills-source.json"):
        shutil.copyfile(ROOT / filename, tmp_path / filename)
    return tmp_path


def verify(checkout, operation="verify", env=None):
    return subprocess.run(  # noqa: S603 -- current Python and repository-owned CLI, explicit argv
        [sys.executable, str(ROOT / "scripts/agent_skills.py"), "--root", str(checkout), operation],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def test_clean_project_copy_verifies_without_installer_or_global_cache(skill_checkout):
    result = verify(skill_checkout)

    assert result.returncode == 0, result.stderr
    assert "27 locked project skills" in result.stdout


def test_modified_supporting_resource_fails_with_actionable_skill_name(skill_checkout):
    resource = skill_checkout / ".agents/skills/tdd/tests.md"
    resource.write_text(resource.read_text() + "\nFictional unreviewed change.\n")

    result = verify(skill_checkout)

    assert result.returncode == 1
    assert "tdd" in result.stderr and "content" in result.stderr


def test_lock_cannot_silently_move_a_skill_to_another_upstream_revision(skill_checkout):
    import json

    lockfile = skill_checkout / "skills-lock.json"
    lock = json.loads(lockfile.read_text())
    lock["skills"]["implement"]["commit"] = "0" * 40
    lockfile.write_text(json.dumps(lock))

    result = verify(skill_checkout)

    assert result.returncode == 1
    assert "implement" in result.stderr and "revision" in result.stderr


def test_broken_client_discovery_link_fails_before_contributor_uses_it(skill_checkout):
    link = skill_checkout / ".claude/skills/to-spec"
    link.unlink()
    link.symlink_to("../../.agents/skills/missing")

    result = verify(skill_checkout)

    assert result.returncode == 1
    assert "to-spec" in result.stderr and "discovery" in result.stderr


def test_restore_rejects_an_unreviewed_revision_before_using_an_installer(skill_checkout):
    import json

    lockfile = skill_checkout / "skills-lock.json"
    lock = json.loads(lockfile.read_text())
    lock["skills"]["implement"]["commit"] = "0" * 40
    lockfile.write_text(json.dumps(lock))

    result = verify(skill_checkout, "restore", dict(os.environ, PATH=""))

    assert result.returncode == 1
    assert "implement" in result.stderr and "revision" in result.stderr


def test_restore_cannot_turn_project_configuration_into_global_install_flags(skill_checkout):
    import json

    sourcefile = skill_checkout / "skills-source.json"
    source = json.loads(sourcefile.read_text())
    source["agents"] = ["--global"]
    sourcefile.write_text(json.dumps(source))

    result = verify(skill_checkout, "restore", dict(os.environ, PATH=""))

    assert result.returncode == 1
    assert "agent" in result.stderr
