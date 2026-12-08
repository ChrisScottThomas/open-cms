# Migration continuation after PR #40

Status: approved destination publication complete and verified. Development cutover
is recorded under [ADR-012](../../../adrs/012-development-migration.md). The
[migration-record PR #55](https://github.com/Mastek4Good/open-cms/pull/55) awaits
normal review and merge. Source-side notices and remaining feature checks are
still outstanding; the full migration tracker remains open.

## Decision and scope

After PR #40 merged, Chris Scott Thomas asked to continue #39. He confirmed
that development can cut over today, the demo URL will change, and a temporary
delivery gap is acceptable for this community project. The existing deployed
SHA and update/recovery mechanism are unknown. Chris owns the demo arrangements
and will post to Slack himself. The next demonstration should use a verified
new URL, deployed revision and recovery procedure; these are follow-ups rather
than development-cutover gates.

The contributor explicitly approved publication after reviewing the prepared plan.
Tracker [#39](https://github.com/Mastek4Good/open-cms/issues/39) has been reopened.
Automatic review initially required explicit issue-edit authorisation; that gate
is resolved. The connector then returned a permissions error, so the approved
writes used Chris's authenticated GitHub CLI. The
[published mapping](publication.json) records the resulting URLs and dispositions.

## Fresh evidence

The read-only inventory ran from 14:34:38 to 14:37:40 UTC on 6 December 2026.
All source issue records, discussions, PR heads, draft flags, branches and tags
are byte-for-byte unchanged from the earlier capture. Destination main is now
`ef0c9151ce24458cc74b7e6f8d1a2cb7dc9c7254`, the merge of PR #40. At that capture, destination #39
was closed. Publication subsequently reopened it; PR #40 and main/base metadata
explain the other capture deltas. The [publication verification](publication-verification.json)
records current states.

[Capture hashes](refresh.json) cover every refreshed file. The
[metadata deltas](refresh-deltas.json) record changed fields without duplicating
unchanged source discussions. Full refreshed capture and the initial recovery
bundle are retained locally under the repository's ignored
`backups/migration-issue-39/` directory. These are local recovery copies, not
an off-site backup or a deployment backup.

## Contributions

Thirteen published fork branches, `migration/source-pr-<number>`, each retain both the
original source head and the merged destination baseline as ancestors. All four
source drafts remain drafts in the published replacements. [PR bodies](pull-requests/)
link original authors, discussions, initial heads, destination issues, dependencies
and limitations. Do not copy source closing shorthand to the wrong tracker.

Source #44 is already preserved in merged destination PR #40 and maps to it;
creating an empty duplicate would add no reviewable contribution. Source #37's
original commits are retained separately, with a provenance note as the only
change to the consolidated guidance. Its source discussion remains open for
normal author/reviewer agreement.

Migration fixes retain destination security changes, modern Python annotations
and formatting. For source #30, an indentation error is fixed, deleted regression
tests are retained, and the home-screen assertion and worker guide reflect the
intended My cases list. Source #36's worker-filter annotation is updated to the
destination syntax. No new edit route or feature scope was added to a draft.

Review housing #33/#38/#43 together and reporting #32/#39/#40 together. Search
#34 and worker filter #36 share a list page. Edit backend #41 overlaps the
outcome field in #40. Individual green suites do not validate those combinations
or grant merge authority.

## Publication and remaining work

All 14 active source contributions now have verified destination dispositions:
13 replacement PRs, plus source #44 already preserved by merged destination #40.
No original source discussion or PR was closed.

| Original contribution | Destination | State |
| --- | --- | --- |
| [source #30](https://github.com/enkaypeter/quick-capture/pull/30) | [destination #42](https://github.com/Mastek4Good/open-cms/pull/42) | draft |
| [source #31](https://github.com/enkaypeter/quick-capture/pull/31) | [destination #43](https://github.com/Mastek4Good/open-cms/pull/43) | open |
| [source #32](https://github.com/enkaypeter/quick-capture/pull/32) | [destination #44](https://github.com/Mastek4Good/open-cms/pull/44) | open |
| [source #33](https://github.com/enkaypeter/quick-capture/pull/33) | [destination #45](https://github.com/Mastek4Good/open-cms/pull/45) | open |
| [source #34](https://github.com/enkaypeter/quick-capture/pull/34) | [destination #46](https://github.com/Mastek4Good/open-cms/pull/46) | open |
| [source #36](https://github.com/enkaypeter/quick-capture/pull/36) | [destination #47](https://github.com/Mastek4Good/open-cms/pull/47) | draft |
| [source #37](https://github.com/enkaypeter/quick-capture/pull/37) | [destination #48](https://github.com/Mastek4Good/open-cms/pull/48) | open |
| [source #38](https://github.com/enkaypeter/quick-capture/pull/38) | [destination #49](https://github.com/Mastek4Good/open-cms/pull/49) | open |
| [source #39](https://github.com/enkaypeter/quick-capture/pull/39) | [destination #50](https://github.com/Mastek4Good/open-cms/pull/50) | open |
| [source #40](https://github.com/enkaypeter/quick-capture/pull/40) | [destination #51](https://github.com/Mastek4Good/open-cms/pull/51) | open |
| [source #41](https://github.com/enkaypeter/quick-capture/pull/41) | [destination #52](https://github.com/Mastek4Good/open-cms/pull/52) | draft |
| [source #42](https://github.com/enkaypeter/quick-capture/pull/42) | [destination #53](https://github.com/Mastek4Good/open-cms/pull/53) | open |
| [source #43](https://github.com/enkaypeter/quick-capture/pull/43) | [destination #54](https://github.com/Mastek4Good/open-cms/pull/54) | draft |
| [source #44](https://github.com/enkaypeter/quick-capture/pull/44) | [destination #40](https://github.com/Mastek4Good/open-cms/pull/40) | merged baseline |

The 25 existing SOTS issues were reused. SOTS-01 (#4) and SOTS-02 (#5), delivered
by destination CI/guidance, remain closed with a completed reason. The other 23
requirements are open again. Missing SOTS-26 is now
[issue #41](https://github.com/Mastek4Good/open-cms/issues/41), open with
`needs-triage` and its original claim attributed. Each of the 25 existing issues
has one migration note linking its source discussion and any replacement PR.
Existing labels and assignees match the pre-publication capture; no account was
assigned or native approval copied. Reopening a requirement confers no readiness
label. [Publication verification](publication-verification.json) records these checks.

The final comparison verified unchanged source issue titles/bodies/states/labels/
assignees, all original PR heads/drafts, both upstream repositories' branch tips,
and all four release tags. Only Chris's fork received new branch refs. A retry
must reuse these recorded PR/issue URLs and notice markers instead of duplicating
objects.

Remaining work is normal review/merge of the migration record and feature PRs,
375px visual checks for UI contributions, the original unfinished draft work,
and source redirects/supersession notices by an authorised source maintainer.
Current source access is read-only. The source remains available; it was not
archived. Chris will post the Slack update himself. No merge, deployment, source
notice or Slack post was performed during destination publication.

## Verification

[Per-branch results](checks.json) record a full suite for all thirteen prepared
branches. Twelve pass. The model-only source #43 draft has two demo-data failures
(322 pass); its newly added projects lack seeded examples. The same two failures
reproduce on its original source head, so the migration retains it as an unfinished
draft rather than completing the feature. [Failure output](source-43-failures.txt)
is retained for review. All branches pass Ruff lint and formatting, and retain
the baseline lockfile unchanged. Source #30 passed its focused file (22 tests)
and a fresh full suite (324 tests) after its assertion update.

| Branch | Full suite | Ruff lint/format |
| --- | --- | --- |
| source #30 | 324 passed, 3 warnings after the retained home-screen assertion was updated; focused file: 22 passed | pass |
| source #31 | 327 passed, 3 warnings | pass |
| source #32 | 326 passed, 3 warnings | pass |
| source #33 | 330 passed, 3 warnings | pass |
| source #34 | 332 passed, 3 warnings | pass |
| source #36 | 325 passed, 3 warnings | pass |
| source #37 | 324 passed, 3 warnings | pass |
| source #38 | 329 passed, 3 warnings | pass |
| source #39 | 348 passed, 3 warnings | pass |
| source #40 | 344 passed, 3 warnings | pass |
| source #41 | 325 passed, 3 warnings | pass |
| source #42 | 333 passed, 3 warnings | pass |
| source #43 | 2 failed, 322 passed, 3 warnings | pass |

The root continuation changes passed 21 documentation checks. An earlier full
run reached 323 passes and one broken-link failure while this record was still
being written; the completed links pass the focused check. Final root verification passed: `uv run pytest -q` reported **324 passed**,
with three existing SQLAlchemy warnings (60.81 seconds). `uv run ruff check .`,
`uv run ruff format --check .`, `uv lock --check` and the full
`uv run pre-commit run --all-files` hooks passed. The hooks normalised trailing
whitespace in the retained failure output before the successful rerun. No type checker is configured. `uv` panicked under the macOS
sandbox; the required checks run with normal macOS access instead.

[Recovery verification](recovery.json) records the durable local bundle checksum.
Restoring it into a disposable mirror reproduced all 112 recovery and contribution
refs. The bundle is in ignored `backups/migration-issue-39/continuation.bundle`,
not temporary storage; it is still a local copy, not an off-site backup.
A fresh 375px visual check is unrun: browser access was unavailable and
native Chrome access was not approved. All eleven UI-affecting snapshots render
public and authenticated pages with fictional seeded cases, which establishes
route rendering but does not establish phone layout or tap-target usability.

Destination baseline CI and Security workflows report success. Published PR
checks now provide fresh lockfile, lint/format, title, test, CodeQL, dependency-audit
and secret-scan evidence; see the timestamped [snapshot](publication-verification.json).
The dependency-audit job remains report-only in the existing workflow, so green
workflow status is not proof that all advisory risk is resolved. The Settled-split
draft's failing test check agrees with its two local demo-data failures. The refreshed snapshot records all contribution checks completed: twelve PRs
have nine successful checks each, and draft #54 has eight successful checks plus
the expected failing test check. Its remote test log confirms the same two
`test_demo_data.py` failures as the local and original-source runs.
Docker and host verification remain unrun. Accepted ADR-010 and the development
guide describe a Docker CI job, but it is absent from the current workflow and
was also absent at the pre-migration destination revision `76bb940`. This is a
pre-existing discrepancy to resolve; the implementation does not supersede that
accepted requirement. No workflow was changed by this migration. No type checker is configured under ADR-010.
Feature drafts retain their original unfinished scope; passing tests alone does
not establish acceptance-criteria completion.

AI assistance: Codex refreshed evidence, retained Git history, resolved migration
conflicts, prepared attributed publication text, ran local checks and recorded
Chris's cutover decision. The contributor remains responsible for review.

## Independent review

Fixed point: merged PR #40, `ef0c9151ce24458cc74b7e6f8d1a2cb7dc9c7254`.
The Standards and Spec reviewers inspected both this continuation and its thirteen
prepared branches independently. Standards found two handover issues: trailing
whitespace in the retained failure output, and the missing final root check result.
Both are corrected above. No migration-introduced runtime/security defect or
additional code-smell finding was reported. Spec reported no actionable findings
within this preparation slice. The review covered preparation before publication. Destination publication is now
verified above; source notices, phone layout and review/merge remain outstanding.

Both reviewers verified the original-head/baseline ancestry and publication-head
consistency. The Spec reviewer independently verified the bundle checksum and
`git bundle verify`. They did not rerun the application suites or browser checks.

## Approved publication verification

After approval, the read-only comparison verified all 13 exact published heads,
four draft flags, 25 issue dispositions with unique attribution notes, the single
SOTS-26 counterpart, and unchanged upstream branches/tags. All 44 source issue/PR
records retain their titles, bodies, states, labels and assignees. The original
source remains available for historical reviews and discussions. This verifies
the destination publication phase, not completion of every #39 requirement.

## Independent publication review

Fixed points: `b51ee2a..bec2008`. Separate Standards and Spec reviews reported
zero findings in the approved publication phase. They checked the issue/PR/body
mappings, four draft flags, labels/assignees, all original-head/baseline ancestry,
and honest completion wording against the recorded evidence. They did not rerun
application/browser checks or independently query live GitHub. Live publication
assertions were performed by the primary agent and recorded in the verification
snapshot. No runtime or workflow change was introduced during publication.
