# Merge rule rehearsal

This record tracks [issue #65](https://github.com/Mastek4Good/open-cms/issues/65)
and the rollout of [ADR-013](adrs/013-pull-request-merge-enforcement.md).

## Fork PR evidence

The exact required check name is `PR validation`, published by GitHub Actions
from the `CI` workflow.

| Scenario | Revision and result |
| --- | --- |
| Full validation succeeds | [Fork PR #68](https://github.com/Mastek4Good/open-cms/pull/68) at head `59a3891d35c05d19ca32317bd238cea6eff356a3`. [PR validation passed](https://github.com/Mastek4Good/open-cms/actions/runs/47848988657/job/146733924246). |
| Chromium at 375px succeeds | [Browser job for PR #68](https://github.com/Mastek4Good/open-cms/actions/runs/47848988657/job/146732584335). The browser artifact records the checked-out merge revision `b5cbdf4ec0a3f0238010ed55a965ac22cc2ad4ea`. |
| Docs-only validation succeeds | Pending a fork PR run. |
| A required job fails on a mixed PR | Pending a controlled failure on a fork PR. |
| A corrected mixed PR passes | Pending a passing run on the corrected revision of the failure rehearsal. |
| A qualifying reviewer approves | Pending a human approval on the corrected revision. PR #68 had no submitted review. |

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
an actual qualifying review before activation. [GitHub's review rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets#require-a-pull-request-before-merging)

## Activation and verification

The active default-branch ruleset protects against deletion and force pushes.
After the rehearsal, an authorised maintainer should extend the ruleset for
`main` to require a pull request, one approving review, dismissal of stale
approvals after new code changes, and the `PR validation` check from GitHub
Actions. Keep the deletion and force-push protections.

Use the merge panel on an open, ready PR to verify that GitHub blocks merging
when the required check is missing and when approval is missing. After an
eligible reviewer approves a passing revision, push a harmless reviewable change
on the rehearsal branch and confirm GitHub requires fresh approval. Record
what GitHub blocks and link the ruleset, run and review. Update the ADR status
after activation and verification.
