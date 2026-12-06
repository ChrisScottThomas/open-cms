# ADR-012: Move development while preserving demo continuity

Status: Proposed; cutover and delivery agreement pending

Date: 2026-12-06

## Context

[Issue #39](https://github.com/Mastek4Good/open-cms/issues/39) selects the existing
open-cms repository as the intended development home. The source holds active
volunteer contributions and the reported deployment route. Destination-only
security, dependency and CI improvements must survive reconciliation.

## Proposed decision

Reconcile histories on isolated branches, preserve original contribution commits,
and recreate active PRs individually through contributor forks. Retain destination
uv dependencies and CI under ADR-010. Import source guidance with attribution and
retain its continuity decision as ADR-011 until cutover is explicitly agreed.

Before cutover, the team must verify the migration mappings and fresh checks,
record the actual deployed revision and update mechanism, and agree either a
delivery path from reviewed destination changes or a temporary delivery gap with
a named owner and review date. Chris Scott Thomas is the demo operator, as
confirmed during implementation. The team communicates through Slack; summarise
the decision and its participants in the repository.

At the agreed cutover, reconcile final source changes and issue states, then
coordinate source notices with an authorised source maintainer. Publish the
prepared announcement through the agreed Slack sender and channel only after
verification. Source discussions remain available while deployment depends on
that repository. See the [migration record](../migration/README.md).

## Consequences

Development can move without replacing repositories or rewriting main histories.
Preparation leaves the running host and both main branches unchanged. Local
checks establish review evidence only; they do not establish host continuity or
live-data readiness. Until accepted, this proposal does not supersede ADR-011.
