## What changed and why

Migrates [source PR #30](https://github.com/enkaypeter/quick-capture/pull/30) by **Shekhina01** for [destination issue #6](https://github.com/Mastek4Good/open-cms/issues/6), as part of #39. Original branch: `Shekhina01:sots-03-my-cases`. Original head: `29bc8fcd919ff35192e8af8504ec42f3dc000d8c`.

The original commits and authorship are ancestors of this branch, together with destination baseline `ef0c9151ce24458cc74b7e6f8d1a2cb7dc9c7254`. Migration fixes are separate commits. Original discussions, screenshots and AI disclosures remain at the source link. This replacement preserves the original draft flag (true).

The original draft contained a Python indentation error and removed regression tests. The migration fixes the indentation, retains the destination tests, and updates the home-screen assertion and worker guide for the intended My cases layout. Assignment/archive coverage remains for the feature author to complete. The [source maintainer’s readiness question](https://github.com/enkaypeter/quick-capture/pull/30#issuecomment-6943745433) remains historical context; the author’s draft flag is retained.

```text
original source commits + destination baseline -> reconciliation commit(s)
```

## How I checked it

**Before:** the source branch was separate from destination security/quality work.
**After:** both original histories are retained, with migration conflicts resolved.

`.venv/bin/python -m pytest -q`: **324 passed, 3 warnings after the retained home-screen assertion was updated; focused file: 22 passed**. Ruff lint and formatting checks pass. `pyproject.toml` and `uv.lock` match the validated destination baseline exactly (`uv lock --check` passed there).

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

Published as [destination PR #42](https://github.com/Mastek4Good/open-cms/pull/42) from Chris’s fork against upstream `main`. Exact head `6c0f30720559ac9cc8b58a73fcf5f253f31fb463` and original draft state were verified; original source head and merged baseline remain ancestors.

Fresh destination checks: **all nine checks succeeded**, including tests, lockfile, lint/format, PR title, CodeQL, dependency audit and full-history secret scanning.

The dependency-audit job remains report-only by existing configuration. Current CI contains no Docker job, so this is not Docker verification. A 375px visual check remains unrun for UI changes. [Migration record PR #55](https://github.com/Mastek4Good/open-cms/pull/55) records mappings, checks and outstanding source-side notices.
