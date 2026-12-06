# Migration continuation after PR #40

Status: local contribution preparation and validation complete; publication pending approval.
Development cutover is authorised under [ADR-012](../../../adrs/012-development-migration.md).
No replacement PR has been published by this continuation yet.

## Decision and scope

After PR #40 merged, Chris Scott Thomas asked to continue #39. He confirmed
that development can cut over today, the demo URL will change, and a temporary
delivery gap is acceptable for this community project. The existing deployed
SHA and update/recovery mechanism are unknown. Chris owns the demo arrangements
and will post to Slack himself. The next demonstration should use a verified
new URL, deployed revision and recovery procedure; these are follow-ups rather
than development-cutover gates.

The GitHub tracker currently marks #39 completed even though PR #40 explicitly
leaves migration incomplete. Automatic approval review rejected reopening it
without explicit issue-edit authorisation. No issue mutation occurred. The
[publication plan](publication.json) lists the concrete changes awaiting approval.

## Fresh evidence

The read-only inventory ran from 14:34:38 to 14:37:40 UTC on 6 December 2026.
All source issue records, discussions, PR heads, draft flags, branches and tags
are byte-for-byte unchanged from the earlier capture. Destination main is now
`ef0c9151ce24458cc74b7e6f8d1a2cb7dc9c7254`, the merge of PR #40. Destination #39
is closed; the new PR #40 record and main/base metadata explain the other deltas.

[Capture hashes](refresh.json) cover every refreshed file. The
[metadata deltas](refresh-deltas.json) record changed fields without duplicating
unchanged source discussions. Full refreshed capture and the initial recovery
bundle are retained locally under the repository's ignored
`backups/migration-issue-39/` directory. These are local recovery copies, not
an off-site backup or a deployment backup.

## Contributions

Thirteen local branches, `migration/source-pr-<number>`, each retain both the
original source head and the merged destination baseline as ancestors. All four
source drafts remain drafts in the publication plan. [PR bodies](pull-requests/)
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

The plan preserves all 25 existing SOTS issue mappings and the missing SOTS-26
requirement. It includes attributed claims with source links, without assigning
accounts or impersonating commenters. Existing labels remain; feature readiness
is not inferred from this migration's label. The proposed exceptions are SOTS-01
(CI) and SOTS-02 (guidance), already delivered in destination main: retain those
issues closed with a completed reason. Other parked issues would reopen to match
the source. SOTS-26 would be created once with `needs-triage`.

Publish through Chris's fork against upstream main only after approval. Recheck
heads and search for existing replacements before creating anything; record and
verify returned URLs, exact heads, draft flags and original-head ancestry. Keep
source discussions open. Source redirects/notices and closures require an
authorised source maintainer because current contributor access is read-only.
No source notices, repository archival, feature merge, deployment or Slack post
has been performed or authorised by this preparation.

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

Remote CI, Docker, CodeQL, dependency auditing, full-history secret scanning and
host verification remain unrun here. No type checker is configured under ADR-010.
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
within this preparation slice. Publication, source notices, phone layout and remote
checks remain pending requirements, not completed migration outcomes.

Both reviewers verified the original-head/baseline ancestry and publication-head
consistency. The Spec reviewer independently verified the bundle checksum and
`git bundle verify`. They did not rerun the application suites or browser checks.
