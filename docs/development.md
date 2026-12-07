# Development workflow

How dependencies, code-quality checks and CI fit together. For forking and
raising a pull request, see [CONTRIBUTING.md](../CONTRIBUTING.md).

## Overview

| Concern | Tool | Defined in |
| --- | --- | --- |
| Dependencies and Python version | [uv](https://docs.astral.sh/uv/) | `pyproject.toml`, `uv.lock`, `.python-version` |
| Lint and format | [ruff](https://docs.astral.sh/ruff/) | `[tool.ruff]` in `pyproject.toml` |
| Tests | pytest | `[tool.pytest.ini_options]` in `pyproject.toml` |
| Local gates | [pre-commit](https://pre-commit.com) | `.pre-commit-config.yaml` |
| Remote gates | GitHub Actions | `.github/workflows/` |
| Dependency updates | Dependabot | `.github/dependabot.yml` |

The reasoning behind these choices is recorded in [ADR-010](adrs/010-uv-and-automated-quality-gates.md).

Local hooks and CI share the same lint, test and hygiene tools. CI selects
checks based on the PR's changed files and also runs GitHub-specific checks.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```bash
uv sync                      # creates .venv from uv.lock, runtime + dev tools
uv run pre-commit install # installs the git hooks (commit, commit-msg, pre-push)
```

uv reads `.python-version` and downloads Python 3.13 if you do not have it.
`uv sync --no-dev` installs runtime dependencies only (what the Dockerfile and a
production host use).

Run everything through uv: `uv run pytest`, `uv run ruff check .`,
`uv run python main.py`. `uv run` uses the project's `.venv` and first brings it
in line with `uv.lock`, so you never need to activate the environment by hand.
(Activating `.venv` and calling tools directly still works if you prefer.)

## Managing dependencies

Dependencies are declared in `pyproject.toml`:

- `[project].dependencies` — what the app needs at runtime.
- `[dependency-groups].dev` — pytest, ruff, pre-commit, pip-audit.

Versions are pinned exactly. `uv.lock` records the full resolved tree
(including transitive dependencies) and **must be committed**.

```bash
uv add <package>==<version>        # runtime dependency
uv add --dev <package>==<version>  # dev-only dependency
uv remove <package>
uv lock --upgrade-package <name>   # bump one package
uv lock --upgrade                  # bump everything
```

`uv add`/`remove` update both `pyproject.toml` and `uv.lock`. If you edit
`pyproject.toml` by hand, run `uv lock`. There are no `requirements*.txt` files.

The app is not a package (`package = false`): uv installs its dependencies but
not the project itself, and code is run from the repo root.

## Local checks

### Pre-commit hooks

pre-commit is only the runner. **Every hook is defined in this repo** (`repo: local`
in `.pre-commit-config.yaml`); nothing is cloned from third-party hook
repositories, so no hook code is fetched from outside the project. The tools
(ruff, uv) are the versions pinned in `uv.lock`, and the file-hygiene checks are
our own code in `hooks/checks.py`, with tests in `tests/test_precommit_hooks.py`.

| Stage | Checks |
| --- | --- |
| commit | ruff lint (with autofix) and ruff format; trailing whitespace; end-of-file; YAML and TOML validity; merge-conflict markers; files over 500 KB; private keys; direct commits to `main` blocked; `uv-lock` (lockfile matches `pyproject.toml`) |
| commit-msg | [Conventional Commits](https://www.conventionalcommits.org): `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert` |
| pre-push | full pytest suite (`pytest -q -x`) |

| Hook id | Implemented by |
| --- | --- |
| `trailing-whitespace`, `end-of-file-fixer`, `check-yaml`, `check-toml`, `check-merge-conflict`, `check-added-large-files`, `detect-private-key`, `no-commit-to-branch`, `conventional-commit` | `hooks/checks.py` |
| `ruff`, `ruff-format` | `uv run ruff` |
| `uv-lock` | `uv lock --check` |
| `pytest` | `uv run pytest` |

To add or change a check, edit `hooks/checks.py` (add it to the `CHECKS` table),
add tests, then reference it from `.pre-commit-config.yaml` with `language: system`
and `entry: uv run python -m hooks.checks <name>`. To skip one hook for a single
run: `SKIP=<hook id> git commit ...`.

If a hook fixes files, the commit is aborted. Review the changes, `git add`
them and commit again. Run all hooks on demand with:

```bash
uv run pre-commit run --all-files
```

Hooks can be bypassed with `--no-verify`. CI still runs the checks that apply
to the pull request.

### Running tools directly

```bash
uv run ruff check .            # lint (add --fix to autofix)
uv run ruff format .           # format (--check to verify only)
uv run pytest -q               # tests
uv run python -m hooks.checks check-yaml <files>   # run one in-repo check by hand
```

### Ruff

Config lives in `pyproject.toml`: line length 100, target Python 3.13, with
rule sets pycodestyle (`E`, `W`), pyflakes (`F`), isort (`I`), bugbear (`B`),
pyupgrade (`UP`), bandit-style security checks (`S`) and simplifications
(`SIM`). Per-file ignores carry a comment explaining why. Prefer fixing the
code; add an ignore only with a reason.

## Continuous integration

### `ci.yml` — every pull request and push to `main`

| Job | What it does |
| --- | --- |
| Lockfile up to date | `uv lock --check` — fails if `uv.lock` is stale |
| Lint & format | `uv sync --locked`, `ruff check`, `ruff format --check` |
| Tests | `uv sync --locked`, `pytest` |
| File hygiene | Runs the repository's pre-commit hygiene hooks |
| Conventional PR title | PR titles must follow Conventional Commits |

`--locked` makes CI fail rather than silently re-resolve, so CI always tests
exactly what is in `uv.lock`.

### `security.yml` — called by PR validation, runs on `main` and weekly (Monday)

| Job | What it does |
| --- | --- |
| Dependency audit | `pip-audit` over the locked runtime dependencies. A failure blocks full PR validation |
| CodeQL | static analysis for Python and JavaScript/TypeScript (vendored code excluded) |
| Secret scan | the gitleaks CLI (MIT) over the full git history, version pinned and checksum verified. Known false positives are listed by fingerprint in `.gitleaksignore` |

### Dependency audit baseline

On 7 December 2026, the [security run on `main`](https://github.com/Mastek4Good/open-cms/actions/runs/47852989728/job/146746321787)
at revision `fc5eb3e` reported no known vulnerabilities in the locked runtime
dependencies. The lockfile last changed in commit `26e0f3a`. The baseline
required no dependency changes or exceptions for
[#66](https://github.com/Mastek4Good/open-cms/issues/66).

In a controlled local check, `pip-audit` reported an advisory from a fictional
PyPI response and exited with status 1. The PR validation tests verify that a
failed audit blocks full validation and that documentation-only PRs skip it.

### Dependabot

Weekly pull requests for Python dependencies (uv, grouped into one PR) and
GitHub Actions; monthly for the Docker base image. Dependabot updates
`uv.lock` too, so these PRs go through the same CI.

### Merge enforcement

[ADR-013](adrs/013-pull-request-merge-enforcement.md) describes the proposed
required checks, review rule and rollout. Open the **PR validation** check
summary in **CI** to see which checks ran and why. A documentation-only PR runs
documentation tests, link checks, file hygiene, secret scanning and PR title
validation. The documentation allowlist covers `README.md`, `CONTRIBUTING.md`,
`GLOSSARY.md`, Markdown under `docs/` and supported images under `docs/images/`.
All other PRs run the full suite, including the required dependency audit.
Current workflows do not build the local development Docker image listed in
ADR-010.

### Recurring validation failures

PR failures stay on the PR. The recurring failure workflow looks at failed
CI, browser and security runs on `main`, including scheduled security runs.
It identifies a failure by workflow, job and first failed step. If there is
no failed step, it uses the job failure itself.

A matching failure in two distinct runs triggers an issue with
`needs-triage`. Two runs can test the same commit. Retrying a run counts once.
The workflow uses the available Actions history for earlier occurrences.
It links the run and revision and adds later occurrences to the same issue.

## Browser tests at phone width

The separate [browser-testing guide](browser-testing.md) covers the locked
Playwright/pytest suite, temporary local server and fictional fixtures. Run
`uv run --group browser pytest -c pytest-browser.ini -q` after installing managed
Chromium as described there. The ordinary `uv run pytest -q` suite remains
independent and does not launch a browser. **CI** calls **Mobile browser checks**
for PRs that need the full suite. The browser workflow also runs on pushes to
`main` and supports manual runs. Review its screenshots as well as assertions.

## Docker

The `Dockerfile` is for local development only (see the README). It copies uv
from the official image and runs `uv sync --locked --no-dev` into `/opt/venv`
using only `pyproject.toml` and `uv.lock`, so the dependency layer is cached
until those files change.

## Troubleshooting

- **`uv-lock` hook or CI lockfile job fails** — run `uv lock` and commit `uv.lock`.
- **A hook reformatted my files** — expected; `git add` and commit again.
- **`ModuleNotFoundError: app` under pytest** — run from the repo root;
  `pythonpath = ["."]` is configured for pytest.
- **Commit rejected for message format** — use a prefix such as `feat:` or `fix:`.
- **Commit rejected on `main`** — create a branch (`git switch -c my-change`).
