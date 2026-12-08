# ADR-011: Keep the current repository until deployment can transfer

Status: Superseded for development location by ADR-012 on 2026-12-06;
retained as the historical source decision from PR #44

Source: [PR #44](https://github.com/enkaypeter/quick-capture/pull/44), commit
`3d83e9df3f5d106ff81802b17ade4a0b6729a8f8`. Originally numbered ADR-010;
renumbered here because destination ADR-010 already records uv and quality gates.
The original decision below uses “here” for `enkaypeter/quick-capture`.
[ADR-012](012-development-migration.md) records Chris Scott Thomas’s later
decision to move development and accept a temporary demo delivery gap. The
original source decision below remains unchanged for provenance.

Quick Capture is developed by volunteers for Simon on the Streets. The project
intends to move to another repository, but `enkaypeter/quick-capture` currently
provides the project's deployment route. Moving development before another
repository can deploy would disrupt the ability to deliver customer feedback.

Continue development here using branches in contributors' forks and PRs against
upstream `main`. The repository is owned by a volunteer, so final merge remains
with the owner or maintainers explicitly granted permissions. Encourage peer
reviews to prepare changes for that final review; do not assume additional
repository or deployment permissions.

This accepts a temporary ownership and merge bottleneck in exchange for
deployment continuity. It does not choose a permanent host or declare the app
ready for live data. Existing deployment permissions and the
[go-live requirements](../operations/go-live-checklist.md) remain in force.

Revisit migration when the team has agreed the destination and verified its
deployment, recovery and access arrangements. Capture the cutover decision and
update contributor instructions when that condition is met. Until then,
migration preparation must not block agreed MVP work.
