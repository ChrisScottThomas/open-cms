## What changed and why

Continue #39 after merged PR #40. Record Chris's decision to move development
with a temporary demo delivery gap, and prepare the next migration actions for
review. Chris will post his own Slack update; the old demo revision and recovery
mechanism remain unknown.

```text
source commits + merged baseline
  -> 13 preserved contribution branches (four drafts)
  -> attributed PR bodies, issue/claim plan and fresh checks
source #44 -> already merged destination #40
```

The publication plan reuses the 25 existing SOTS issues and prepares missing
SOTS-26. It proposes retaining delivered CI/guidance issues closed as completed,
reopening the other parked requirements, and reopening the prematurely closed
migration tracker. Publication awaits explicit approval after automatic review
rejected reopening #39 without issue-edit authorisation.

## How I checked it

**Before:** no verified local replacement branches after #40.
**After:** all thirteen branches retain original heads and merged baseline as
ancestors, all four drafts are preserved, and all 112 recovery/contribution refs
match a restored bundle. The checksum, capture hashes, metadata deltas and
per-branch results are recorded in this directory.

- Root `uv run pytest -q`: 324 passed, three existing SQLAlchemy warnings.
- Full suites on all 13 prepared branches: twelve pass. The Settled-split draft
  has two demo-data failures also reproduced on its original source head.
- Ruff lint/format pass on all branches; dependency/CI files remain unchanged.
  Root `uv lock --check` and all pre-commit hooks pass.
- Eleven UI snapshots render with fictional seeded cases. 375px visual checks
  remain unrun because browser access was unavailable/not approved. This record
  itself changes no runtime UI.
- Independent Standards and Spec reviews found no unresolved defect in this
  preparation slice after handover fixes. Neither reran application tests.

Remote CI, Docker, CodeQL, dependency audit, full-history secret scanning and host
verification remain unverified here. Source redirects/notices still require an
authorised source maintainer. This PR does not complete #39.

## Review notes

ADR-012 now supersedes ADR-011 for development location. The accepted delivery
gap removes the old host evidence gate; it grants no deployment or merge power.
Inspect the attributed branch descriptions and dependencies before reviewing each
feature. Inherited unfinished edit-backend and Settled-split work remains draft.

**Door:** two-way. Documents and plans can be revised through follow-up PRs.
**Blast radius:** contributors. This PR records decisions and preparation; it
performs no repository replacement, history rewrite, feature merge or deployment.

## Checklist

- [x] The local preparation slice and remaining limitations are recorded.
- [x] Fresh checks and meaningful existing coverage are recorded above.
- [x] No schema change in this record; contribution schema work is separately reviewed.
- [x] No UI change in this record; contribution phone checks remain disclosed.
- [x] Affected migration and decision documents are updated.
- [x] Examples, rendered pages and tests use fictional data.
- [x] AI assistance is described below.

## AI assistance

Codex refreshed the inventory, retained original contributions, resolved local
migration conflicts, prepared the publication plan and attributed descriptions,
ran local checks and two independent reviews, and recorded the contributor's
cutover decision. The contributor remains responsible for understanding and
reviewing the generated work.
