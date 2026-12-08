# Shared agent skills for contributors

The repository contains the full released Matt Pocock suite: **27 engineering
and productivity skills**, supporting resources and the upstream MIT licence.
The release catalogue excludes upstream in-progress and miscellaneous experiments.
The skill content is shared at project scope; a personal plugin installation is
not needed. Contributors working without an assistant follow the ordinary
[contribution guide](../CONTRIBUTING.md).

## Check a fresh clone

Complete the normal Python setup first, then run from the repository root:

```bash
uv run python scripts/agent_skills.py verify
uv run python scripts/agent_skills.py list
```

These are offline Python commands. Verification compares all 27 installed skill
folders and supporting files with the lock, checks the source/revision and release
catalogue, and checks the relative Claude discovery links. It needs neither Node
nor a personal plugin cache. The normal app, pytest, Ruff and lockfile commands
remain unchanged and do not run a skills installer.

Open a new agent session in this clone after restoring skills. The agent should
show the project skills, including `to-spec`, `implement`, `tdd`, `code-review`
and `pr`. Seeing files on disk is not enough: confirm discovery in the client.

## Restore the pinned installation

The files are committed, so a regular clone already contains the installation.
Restore missing/damaged files or regenerate the discovery links with:

```bash
uv run python scripts/agent_skills.py restore
uv run python scripts/agent_skills.py verify
```

Restore needs Node.js 22.20 or later, `npx` and network access. The wrapper uses
the exact installer version in [skills-source.json](../skills-source.json) and
the committed [project lock](../skills-lock.json); it never requests a global
installation. The installer fetches public npm/GitHub resources and may make
its documented security-audit/anonymous usage requests. See the
[installer documentation](https://github.com/vercel-labs/skills).

Inspect your Git diff before restoring: the installer repairs changed upstream
files from the locked commit, which overwrites local edits to those files.
`verify` reports content drift without changing anything. Frozen restoration
keeps the recorded source commit/hash; an inconsistent expected hash fails
rather than silently accepting new content. A failed partial restore can be
retried with the same command, then verified.

Do not edit installed upstream resources to configure this project. Tracker,
triage and domain rules live in [the shared configuration](agents/issue-tracker.md)
and are linked from the canonical [AGENTS.md](../AGENTS.md).

## Client discovery and invocation

The pinned installer uses `.agents/skills` as the shared project copy for Codex
and GitHub Copilot. Relative `.claude/skills` links expose the same content to
Claude Code. They do not copy governance into client-specific instructions.

| Client | How to start | Validation in this change |
| --- | --- | --- |
| Codex | Open the repo, start a new session, and type `$ask-matt` or select the project skill. | CLI 0.174.0 reports all 27 as enabled repo-scoped skills; a read-only `$ask-matt` walkthrough used the project specification/implementation/review resources. |
| Claude Code | Open the repo, start a new session, and type `/ask-matt` or `/to-spec`. | Relative discovery links and CLI 2.1.337 availability checked; interactive/model invocation not yet exercised. |
| GitHub Copilot | Open the repo with a client supporting project skills, confirm `ask-matt` is discovered, then explicitly request that project skill in chat. | Supported by installer 1.10.1; no Copilot CLI/client walkthrough was available here. |

Type skill prompts in the agent chat, not the shell. Project copies use their
skill name; a managed plugin may use a namespace such as `mattpocock-skills:to-spec`.
Check the installed client's menu/help instead of assuming another client's
syntax. [Upstream client guidance](https://github.com/mattpocock/skills#installation-30-second-setup)
explains the supported installation choices.

Use one installation source per agent for this repo. A self-updating personal
plugin and these pinned project copies can otherwise expose duplicate names or
different revisions. Choose which source the session should use through your
client's normal controls; this setup does not uninstall plugins or modify global
settings. If discovery is missing or ambiguous, report the client/version and
verification output rather than claiming the shared workflow ran.

## A scoped issue-to-PR workflow

1. Read [CONTRIBUTING.md](../CONTRIBUTING.md), the chosen issue, existing claims,
   relevant decisions and current code. Scope work before starting.
2. Use `to-spec` when turning an agreed discussion into a specification, and
   `to-tickets` when it needs smaller dependent pieces. Confirm test seams at the
   highest useful boundary. A small clear fix does not need every planning skill
   or another interview.
3. Invoke `implement` for a ready issue. Use `tdd` at agreed seams: show a meaningful
   failing behaviour, then the smallest change that passes it. Use fictional data.
4. Run the documented checks and inspect affected behaviour. The
   [browser-test foundation #56](https://github.com/Mastek4Good/open-cms/issues/56)
   supplies the separate local/Actions 375px suite; until implemented, do not
   describe those checks as run. A green browser assertion does not replace the
   real-phone checklist or visual review.
5. Invoke `code-review` with an explicit base revision and the issue/spec. Its
   independent Standards and Spec reviews ask different questions. Report any
   client limitation that prevents the intended review; do not invent a second
   reviewer or native approval.
6. Use `pr` with the [repository template](../.github/pull_request_template.md).
   Include actual checks, remaining limitations and AI assistance. Resolve findings
   in commits on top. Publish only within the user's authorised scope, through a
   fork targeting upstream `main`.

Workflow skills such as `to-spec` and `implement` are deliberately user-invoked;
reusable disciplines such as `tdd` and `pr` can also be reached for by the agent.
`list` shows that distinction for the pinned catalogue. Use the wider catalogue
when its task fits, rather than automatically running every skill on every change.

A skill grants no GitHub, merge or deployment permissions. Human contributors
remain responsible for understanding the result and arranging normal review.
The existing fictional-data, secret handling, private-transcription and security
rules in [AGENTS.md](../AGENTS.md) continue to apply.

## Safe walkthrough

Use a disposable clone and a fictional task, for example: “Show a local draft
spec for labelling a fictional demonstration button. Do not publish it.” Explicitly
invoke the project's `to-spec`; inspect the resulting draft and test seam. For
`implement`/`code-review`, use a throwaway branch and a tiny fictional fixture,
with a supplied local spec and explicit fixed-point revision. Keep the exercise
local; do not claim live issues, post test comments, merge or deploy.

This walkthrough validates discovery and invocation, not a deterministic model
answer. Codex CLI 0.174.0 first ran the project `ask-matt` as a read-only routing
check. Three separate explicit project-skill invocations then used a disposable
fictional CLI label fixture and an already-agreed command/stdout seam:

| Explicit skill | Observed output | Scope limit |
| --- | --- | --- |
| `$to-spec` | A local draft with all seven specification sections, including the exact fictional stdout contract and tests. | No tracker publication or file edits. |
| `$implement` | Inspection of the fixture and a plan for the failing subprocess test, minimal fix, checks, commit and review sequence. | Dry run only; no test execution, edits or commits. |
| `$code-review` | Review of the actual fixture diff against a supplied local base/spec; the read-only CLI probe exposed the blank label, with Standards and Spec reports kept separate. | One client/session for this onboarding probe, with the independent-review limitation explicitly disclosed. |

Each result identified its pinned project skill under `.agents/skills`; the
fixture remained unchanged by these invocations. No GitHub writes, global
configuration changes or application changes occurred. This verifies that the
installed commands can be explicitly invoked. It does not claim that the dry-run
implementation or single-client review completed a production lifecycle. Real
changes still require actual tests, commits and the intended independent review.
Record the client/version, selected project-skill path, prompt and observed limits
when repeating a walkthrough. The pinned release's full catalogue is retained in
[the upstream manifest](agents/mattpocock-release.json).

## Updates and troubleshooting

[skills-source.json](../skills-source.json) records the reviewed upstream revision,
release, installer version/integrity and project agents. Keep the
[upstream licence](../.agents/MATTPOCOCK-LICENSE) with the installed content.

For an intentional update, choose and review an upstream commit and its released
catalogue, update the exact installer pin only if needed, and use that pinned
installer to add the released catalogue at project scope. Review the lock,
source metadata, all content/resource changes and discovery links together.
Run offline verification, a clean frozen restore, client discovery and the normal
repository checks. Submit that diff for ordinary review; a floating plugin update
is not a repository update. Preserve licence and attribution.

If `verify` reports a modified resource, inspect the diff before restoring. If a
frozen restore reports a hash mismatch, do not regenerate hashes merely to make
it green: inspect the source/revision and reviewed update. Broken Claude links
usually mean symlinks were not preserved by the clone/copy; restore recreates
project links. Windows symlink permissions and Copilot UI behaviour have not been
tested here. Node is needed only for restore/update; use offline verification and
ordinary contribution commands when it is unavailable.
