# ADR-012: Move development while preserving contributions

Status: Accepted development decision; migration execution in progress

Date: 2026-12-06

## Context

[Issue #39](https://github.com/Mastek4Good/open-cms/issues/39) selects the existing
open-cms repository as the development home. The source holds active volunteer
contributions and the reported deployment route. Destination-only security,
dependency and CI improvements must survive reconciliation.

## Decision

Reconcile histories on isolated branches, preserve original contribution commits,
and recreate active PRs individually through contributor forks. Retain destination
uv dependencies and CI under ADR-010. PR #40 merged the reconciled main baseline
and consolidated contribution guidance, including source #44's original commit.

On 6 December 2026, Chris Scott Thomas authorised development cutover and accepted
a temporary delivery gap during the migration conversation. The demo URL will
change, and the community project does not require continuous demo availability.
The current deployed SHA and update/recovery mechanism are unknown; they are no
longer prerequisites for development cutover. Do not invent those facts or describe
the development baseline as deployed.

Chris owns the demo arrangements and will post the Slack update himself. Review
the delivery gap before the next demonstration. That review point is recorded
here as an operational follow-up; the conversation did not establish a hosting
solution or deployment date. Verify the new demo URL, revision and recovery
procedure when delivery resumes. This decision does not authorise an agent to
deploy or post to Slack.

Verify migration mappings and fresh checks, reconcile final source changes and
issue states, and coordinate source notices with an authorised source maintainer.
The contributor currently has read access to the source, so source notices and
closures remain a separate permission limitation. Keep original discussions
available. See the [migration record](../migration/README.md) and
[continuation record](../migration/2026-12-06/continuation/README.md).

## Consequences

Development can move without replacing repositories or rewriting main histories.
This decision supersedes ADR-011's requirement to keep development in the source
until delivery can transfer. Further contributions still require normal review
and explicit merge authority. The running host remains outside this migration
work; local checks do not establish deployment or live-data readiness.
