# Merge rule rehearsal

This record tracks [issue #65](https://github.com/Mastek4Good/open-cms/issues/65)
and the rollout of [ADR-013](adrs/013-pull-request-merge-enforcement.md).

## Fork PR evidence

The exact required check name is `PR validation`, published by GitHub Actions
from the `CI` workflow. The check run's source app is `github-actions`
(integration ID `15368`).

| Scenario | Revision and result |
| --- | --- |
| Full validation succeeds | [Fork PR #68](https://github.com/Mastek4Good/open-cms/pull/68) at head `59a3891d35c05d19ca32317bd238cea6eff356a3`. [PR validation passed](https://github.com/Mastek4Good/open-cms/actions/runs/47848988657/job/146733924246). |
| Chromium at 375px succeeds | [Browser job for PR #68](https://github.com/Mastek4Good/open-cms/actions/runs/47848988657/job/146732584335). The browser artifact records the checked-out merge revision `b5cbdf4ec0a3f0238010ed55a965ac22cc2ad4ea`. |
| Docs-only validation succeeds | [Fork PR #69](https://github.com/Mastek4Good/open-cms/pull/69) at head `afbb408aecf2bea996e42f55d8d0e5720264d583`. [PR validation passed](https://github.com/Mastek4Good/open-cms/actions/runs/47857493527/job/146762560499) with documentation tests, file hygiene, secret scanning and title validation. Full checks were skipped. |
| A required job fails on a mixed PR | [Fork PR #70](https://github.com/Mastek4Good/open-cms/pull/70) at head `0f1d2372d2e4138a47506eb739599084602e3958`. The temporary probe returned a failure after the real [dependency audit](https://github.com/Mastek4Good/open-cms/actions/runs/47857663357/job/146763023632). [PR validation failed](https://github.com/Mastek4Good/open-cms/actions/runs/47857663357/job/146764594943). |
| A corrected mixed PR passes | [Fork PR #70](https://github.com/Mastek4Good/open-cms/pull/70) at head `ea8286cf0d775f973beb4f420b7a7e75f0c87410`. The probe was removed. The [locked audit](https://github.com/Mastek4Good/open-cms/actions/runs/47858279311/job/146765153855) and [PR validation](https://github.com/Mastek4Good/open-cms/actions/runs/47858279311/job/146766681564) passed. |
| A qualifying reviewer approves | Pending a human approval on the corrected revision. PR #68 had no submitted review. |
| Recurring failure replay | Pending a live replay in a trusted rehearsal repository. [Issue #64](https://github.com/Mastek4Good/open-cms/issues/64) covers replay and deduplication in automated tests. Fork PR failures are ineligible for issue filing. |

On the docs-only PR, check that the summary lists documentation tests and links,
file hygiene, secret scanning and title validation. The other jobs should show
as skipped or inapplicable. For the mixed rehearsal, use a temporary failure
in an applicable check on a draft PR, then remove it and confirm the corrected
revision passes. The dependency audit work in
[#66](https://github.com/Mastek4Good/open-cms/issues/66) can supply this evidence
once that audit is blocking. Record the fork PR, both tested revisions and the
check links.

## Reviewer eligibility

A qualifying approval comes from someone other than the author with write
access or higher on `Mastek4Good/open-cms`. The repository has other admins who
qualify by access for a maintainer-authored PR. Confirm availability and record
an actual qualifying review before activation. GitHub prevents authors from
approving their own PRs. [GitHub's review rules](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request)

## Activation and verification

The active default-branch ruleset protects against deletion and force pushes.
After the rehearsal, an authorised maintainer should extend the ruleset for
`main` to require a pull request, one approving review, dismissal of stale
approvals after new code changes, and the `PR validation` check from GitHub
Actions. Keep the deletion and force-push protections. Verify that routine
maintainer merges are subject to the rules.

Use the merge panel on ready rehearsal PRs to verify each requirement
independently.

- With passing checks and no qualifying approval, confirm that GitHub blocks merging.
- With a qualifying approval and an absent or pending required check, confirm that GitHub blocks merging.
- After approval of a passing revision, push a harmless reviewable change and confirm that GitHub requires fresh approval.

Record what GitHub blocks and link the ruleset, runs and reviews. Update the ADR
status after activation and verification.
