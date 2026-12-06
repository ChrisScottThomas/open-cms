## What changed and why

Migrates [source PR #37](https://github.com/enkaypeter/quick-capture/pull/37) by **arjan07** for [destination issue #5](https://github.com/Mastek4Good/open-cms/issues/5), as part of #39. Original branch: `arjan07:sots-02-contribution-docs`. Original head: `e9fdf310dcc0957d487d0618243db0fdf7e158a7`.

The original commits and authorship are ancestors of this branch, together with destination baseline `ef0c9151ce24458cc74b7e6f8d1a2cb7dc9c7254`. Migration fixes are separate commits. Original discussions, screenshots and AI disclosures remain at the source link. This replacement preserves the original draft flag (false).

PR #40 already consolidated this guidance with source #44 and destination uv conventions. This branch retains the original #37 commits as ancestors and adds the provenance note, without reinstating competing instructions. Author/reviewer agreement is still required before superseding the source PR.

```text
original source commits + destination baseline -> reconciliation commit(s)
```

## How I checked it

**Before:** the source branch was separate from destination security/quality work.
**After:** both original histories are retained, with migration conflicts resolved.

`.venv/bin/python -m pytest -q`: **324 passed, 3 warnings in 59.11s**. Ruff lint and formatting checks pass. `pyproject.toml` and `uv.lock` match the validated destination baseline exactly (`uv lock --check` passed there).

Documentation only; no runtime or UI change, so a phone-width check is not applicable. At local preparation, remote CI/security checks had not run; their fresh results are recorded below. Docker remains unverified. Existing source checks and approvals are historical and do not approve this combination.

## Review notes

This is an individually migrated contribution. Review against the destination baseline and the linked issue; inspect dependencies above before integration. No source issues or PRs have been closed, no feature was merged, and the running demo was not touched. ADR-010 quality conventions and the existing security controls remain in force.

**Door:** two-way for code changes through reviewed follow-ups; schema changes need forward migrations.
**Blast radius:** contributors. No merge or deployment is authorised by this replacement.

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

Published as [destination PR #48](https://github.com/Mastek4Good/open-cms/pull/48) from Chris’s fork against upstream `main`. Exact head `5a60075cf8cd8fdba547eea6e88dfd20ed1e5f86` and original draft state were verified; original source head and merged baseline remain ancestors.

Fresh destination checks: **all nine checks succeeded**, including tests, lockfile, lint/format, PR title, CodeQL, dependency audit and full-history secret scanning.

The dependency-audit job remains report-only by existing configuration. Current CI contains no Docker job, so this is not Docker verification. A 375px visual check remains unrun for UI changes. [Migration record PR #55](https://github.com/Mastek4Good/open-cms/pull/55) records mappings, checks and outstanding source-side notices.
