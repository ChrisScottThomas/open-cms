## What changed and why

Continue #39 after merged PR #40. The contributor approved destination publication
and development cutover with a temporary demo delivery gap. Chris will post his
own Slack update; the old demo revision and recovery mechanism remain unknown.

```text
original source commits + merged destination baseline
  -> 13 published replacement PRs (#42–#54; four drafts)
source #44 -> already merged destination #40
26 source requirements -> 25 reused issues + new SOTS-26 (#41)
```

This record contains the final issue/PR/claim mapping and checks. SOTS-01 (#4)
and SOTS-02 (#5), already delivered by CI/guidance, remain closed as completed.
The other 23 parked requirements are reopened. Missing SOTS-26 is #41, open with
`needs-triage`. Tracker #39 remains open for outstanding migration work.

## How I checked it

**Before:** the approved plan had unpublished branches and parked issue states.
**After:** all 13 exact PR heads and four draft flags are verified against the
original plan. Every original source head and destination baseline is retained
as an ancestor. All 25 existing issues have one attributed migration note; existing
labels and assignees are unchanged. Both upstream repositories' branch tips,
release tags and all 44 source issue/PR bodies and states are unchanged.

- Local root full suite: **324 passed**, three existing SQLAlchemy warnings.
  Documentation checks: **21 passed**. Ruff, lockfile and all pre-commit hooks pass.
- Twelve contribution full suites pass. Draft #54 retains two demo-project
  coverage failures reproduced on its original source head; 322 tests pass.
- Fresh destination checks: all nine checks green on each of twelve replacement
  PRs. Draft #54 has eight successful checks and the expected failing test check;
  its remote log confirms the same two failures.
- CodeQL, dependency audit and full-history secret scanning report success.
  Dependency auditing remains report-only under the existing workflow.
- Recovery bundle restored all 112 recovery/contribution refs with matching tips.
  Exact hashes, check URLs and the verified mapping are in this directory.

375px visual checks remain unrun; eleven UI snapshots rendered with fictional
seeded cases. Docker/host checks remain unrun. Accepted ADR-010 describes a Docker
CI job, but the unchanged destination workflow lacks it even at pre-migration
revision `76bb940`; that existing discrepancy still needs resolution. No workflow
has been changed here, and passing current CI does not supersede the ADR.

## Review notes

ADR-012 supersedes ADR-011 for development location and records the accepted
delivery gap. Contributor guidance now reflects the published tracker and PRs.
Original source discussions remain open. Source notices/redirects require an
authorised source maintainer; current source access is read-only. Review/merge of
this record and the individual features, visual checks and original draft work
remain outstanding. This PR does not close #39.

**Door:** two-way. Documents and evidence can be corrected in follow-up PRs.
**Blast radius:** contributors. No repository replacement, history rewrite,
feature merge, deployment, source closure/notice or Slack post was performed.

## Checklist

- [x] Approved destination publication and remaining limitations are recorded.
- [x] Fresh local and remote check results are linked above and in the mapping.
- [x] No schema change in this record; contribution schema work is separately reviewed.
- [x] No UI change in this record; contribution phone checks remain disclosed.
- [x] Contributor and migration guidance reflect the published state.
- [x] Examples, rendered pages and tests use fictional data.
- [x] AI assistance is described below.

## AI assistance

Codex preserved original contributions, resolved local migration conflicts,
prepared and published the approved destination plan, verified the resulting
objects and unchanged source/upstream refs, and recorded checks and the cutover
decision. Independent Standards and Spec reviews of both preparation and publication
reported no unresolved defects after handover fixes. Publication reviewers
checked local evidence/history; the primary agent performed live verification. The contributor remains responsible for reviewing the work.
