## What changed and why

Migrates [source PR #43](https://github.com/enkaypeter/quick-capture/pull/43) by **SarahLSmith** for [destination issue #11](https://github.com/Mastek4Good/open-cms/issues/11), as part of #39. Original branch: `SarahLSmith:sots-08-split-settled`. Original head: `2df3ebba6dfbaeb57e175f2b530ee96f5f95b3ca`.

The original commits and authorship are ancestors of this branch, together with destination baseline `ef0c9151ce24458cc74b7e6f8d1a2cb7dc9c7254`. Migration fixes are separate commits. Original discussions, screenshots and AI disclosures remain at the source link. This replacement preserves the original draft flag (true).

Preserves the unfinished model-only draft, including the legacy Settled option. Two destination demo-data tests fail because the added projects lack seeded examples. The same failures reproduce on the original source head. Templates and demo coverage still need reconciliation; do not treat it as a completed feature. Coordinate with source #33 and #38.

```text
original source commits + destination baseline -> reconciliation commit(s)
```

## How I checked it

**Before:** the source branch was separate from destination security/quality work.
**After:** both original histories are retained, with migration conflicts resolved.

`.venv/bin/python -m pytest -q`: **2 failed, 322 passed, 3 warnings in 60.56s (0:01:00)**. Ruff lint and formatting checks pass. `pyproject.toml` and `uv.lock` match the validated destination baseline exactly (`uv lock --check` passed there).

The existing route/service tests use fictional data. Rendered public and authenticated pages load with fictional seeded cases. A fresh 375px visual check remains unrun because browser access was unavailable/not approved. At local preparation, remote CI/security checks had not run; their fresh results are recorded below. Docker remains unverified. Existing source checks and approvals are historical and do not approve this combination.

## Review notes

This is an individually migrated contribution. Review against the destination baseline and the linked issue; inspect dependencies above before integration. No source issues or PRs have been closed, no feature was merged, and the running demo was not touched. ADR-010 quality conventions and the existing security controls remain in force.

**Door:** two-way for code changes through reviewed follow-ups; schema changes need forward migrations.
**Blast radius:** workers. No merge or deployment is authorised by this replacement.

## Checklist

- [ ] The change meets the agreed issue outcome (feature review remains required).
- [x] Fresh local test results are recorded above (including failures).
- [ ] Schema changes have an idempotent migration, or are not applicable.
- [ ] UI checked at 375px, or not applicable.
- [ ] Affected documentation and demo data are updated.
- [x] Examples, tests and rendered pages use fictional data.
- [x] AI assistance is described below.

## AI assistance

Codex retained original Git history, resolved migration conflicts, adapted formatting/type annotations to destination conventions, ran local checks and prepared this attributed replacement. The contributor remains responsible for reviewing agent-generated work.

<!-- issue-39-publication-verification -->

## Destination publication verification

Published as [destination PR #54](https://github.com/Mastek4Good/open-cms/pull/54) from Chris’s fork against upstream `main`. Exact head `e1825a369c04044703bbdbd619fb3771466f25f5` and original draft state were verified; original source head and merged baseline remain ancestors.

Fresh destination checks: eight successful checks; **Tests (Python 3.13) fails** with the same two demo-project coverage failures reproduced locally and on the original source head (322 pass). This remains an unfinished draft.

The dependency-audit job remains report-only by existing configuration. Current CI contains no Docker job, so this is not Docker verification. A 375px visual check remains unrun for UI changes. [Migration record PR #55](https://github.com/Mastek4Good/open-cms/pull/55) records mappings, checks and outstanding source-side notices.
