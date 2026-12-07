"""Offline verification and pinned project-local restore of the shared agent skills."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def content_hash(folder):
    """Use the installer's documented v2 hash; this pinned release has no symlinked resources."""
    digest = hashlib.sha256()
    files = []
    for path in folder.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"{folder.name}: unexpected symlink in upstream content")
        relative = path.relative_to(folder)
        if (
            path.is_file()
            and path.name != "metadata.json"
            and not any(
                part in {".git", "__pycache__", "__pypackages__"} for part in relative.parts
            )
        ):
            files.append((relative.as_posix().encode(), path))
    for relative, path in sorted(files):
        data = path.read_bytes()
        if b"\0" not in data:
            data = data.replace(b"\r\n", b"\n")
        digest.update(relative + b"\0" + str(len(data)).encode() + b"\0" + data)
    return digest.hexdigest()


def configuration(root):
    source = json.loads((root / "skills-source.json").read_text())
    if not re.fullmatch(r"[0-9a-f]{40}", source["commit"]):
        raise ValueError("The upstream revision must be a full Git commit")
    if not re.fullmatch(r"\d+\.\d+\.\d+", source["installer"]["version"]):
        raise ValueError("The installer must be pinned to an exact version")
    agents = source["agents"]
    if (
        not isinstance(agents, list)
        or not agents
        or any(
            not isinstance(agent, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", agent)
            for agent in agents
        )
    ):
        raise ValueError("Project agent names must be explicit names, not installer flags")
    catalogue = json.loads((root / source["catalogue"]).read_text())
    paths = {Path(path).name: path.removeprefix("./") + "/SKILL.md" for path in catalogue["skills"]}
    expected = set(paths)
    locked = json.loads((root / "skills-lock.json").read_text())
    if locked["version"] != 2 or set(locked["skills"]) != expected:
        raise ValueError("Project skill lock does not match the released catalogue")
    for name, entry in locked["skills"].items():
        wanted = {
            "source": source["source"],
            "sourceType": "github",
            "commit": source["commit"],
            "ref": source["commit"],
            "skillPath": paths[name],
        }
        if any(entry.get(key) != value for key, value in wanted.items()):
            raise ValueError(f"{name}: source/revision differs from the reviewed release")
    if catalogue["version"] != source["release"] or not (root / source["licence"]).is_file():
        raise ValueError("The released catalogue or upstream licence is missing/inconsistent")
    return source, locked


def verify(root):
    source, locked = configuration(root)
    expected = set(locked["skills"])
    installed = {p.name for p in (root / ".agents/skills").iterdir() if p.is_dir()}
    if installed != expected:
        raise ValueError("Installed project skills do not match the released catalogue")
    for name, entry in locked["skills"].items():
        folder = root / ".agents/skills" / name
        if folder.is_symlink() or not folder.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"{name}: upstream content must be inside this project")
        discovery = root / ".claude/skills" / name
        if (
            not discovery.is_symlink()
            or discovery.readlink().is_absolute()
            or discovery.resolve() != folder.resolve()
        ):
            raise ValueError(
                f"{name}: Claude discovery link is missing or points outside the project"
            )
        if content_hash(folder) != entry["computedHash"]:
            raise ValueError(f"{name}: content differs from skills-lock.json; review or restore it")
    print(f"Verified {len(expected)} locked project skills")
    return source


def restore(root):
    source, _ = configuration(root)
    version = source["installer"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("The installer must be pinned to an exact version")
    executable = shutil.which("npx")
    if executable is None:
        raise ValueError("Restore needs Node.js >=22.20 and npx; offline verify needs only Python")
    subprocess.run(  # noqa: S603 -- reviewed pinned package, explicit argv, project scope only
        [
            executable,
            "--yes",
            f"skills@{version}",
            "install",
            "--frozen-lockfile",
            "--agent",
            *source["agents"],
        ],
        cwd=root,
        check=True,
    )
    verify(root)


def list_skills(root):
    verify(root)
    for folder in sorted((root / ".agents/skills").iterdir()):
        if folder.is_dir():
            text = (folder / "SKILL.md").read_text()
            mode = "user-invoked" if "disable-model-invocation: true" in text else "reusable"
            print(f"{folder.name} ({mode})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("command", choices=["verify", "list", "restore"])
    args = parser.parse_args()
    try:
        {"verify": verify, "list": list_skills, "restore": restore}[args.command](args.root)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
