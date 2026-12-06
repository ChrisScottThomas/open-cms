# Development migration record

Tracking [issue #39](https://github.com/Mastek4Good/open-cms/issues/39).

Status: rehearsal in progress. Neither repository's main branch nor the live
demo has been changed. Active source PRs remain open; replacements are not yet
verified. This record does not announce a completed migration.

The [6 December rehearsal evidence](2026-12-06/README.md) contains the issue and
PR ledger, checks and recovery result. Its [machine-readable mapping](2026-12-06/rehearsal/mapping.json)
retains exact heads and conflict previews; the inventory holds original discussions.

## Repository and guidance decisions

Source: <https://github.com/enkaypeter/quick-capture>.
Destination: <https://github.com/Mastek4Good/open-cms>.

The rehearsal starts at destination `76bb9406a698e8ff2bca83f6967f6231999bd130`.
Source-only main commits `7053324` (CI) and `1ed1d31` (badge) are retained in
history. The destination's uv workflow replaces the source's requirements-based
test workflow, and the badge now points to destination CI. No runtime code
changes are needed to reconcile the main histories.

Bring contribution guidance over before migrating feature PRs. The rehearsal
retains source [PR #44](https://github.com/enkaypeter/quick-capture/pull/44) commit
`3d83e9df3f5d106ff81802b17ade4a0b6729a8f8` as a parent. Its contributor guide,
agent instructions and PR template are adapted for destination uv checks and
fork-based contributions. [PR #37](https://github.com/enkaypeter/quick-capture/pull/37)
is the earlier overlapping proposal by arjan07; #44 credits it. Both proposals
cover claims, early drafts, handovers, layered code, fictional data, phone-width
checks and AI responsibility. One contributor guide now covers those requirements.
The original #37 commit is retained on `migration/source-pr-37`, with this
provenance note as its reviewable change. Its guidance is consolidated above;
author/reviewer agreement is still needed before superseding the source PR.

Destination ADR-010 remains unchanged. Source ADR-010 is retained as
[ADR-011](../adrs/011-repository-and-deployment-continuity.md), with provenance
and its original continuity constraint. [ADR-012](../adrs/012-development-migration.md)
proposes the development/deployment split and awaits the cutover decision.

## Deployment and communications

Chris Scott Thomas confirmed that he operates the demo and that the team uses
Slack. These facts were supplied in the implementation conversation on
6 December 2026. Still required:

- Actual demo URL and deployed full commit SHA, checked against the running host.
- Update mechanism, access and recovery procedure, confirmed by the operator.
- A verified route from reviewed destination changes to the host, or explicit
  acceptance of a delivery gap with an owner and review date.
- Source maintainer authorised to post redirect/supersession notices.
- Slack channel, sender and recorded cutover agreement.

Empty GitHub deployment records do not establish any of these facts. Do not
change the running host during rehearsal. Record operator-observed availability
and deployed SHA before and after preparation; no host check has yet been made.

## Capture and refresh

Run the read-only collector from the repository root, using a new directory:

```bash
python3 scripts/migration_inventory.py /tmp/open-cms-migration-refresh
```

It requires Python 3 and authenticated `gh` read access to both repositories.
Each issue includes its discussion; each active PR includes its original head,
author, base, draft flag, commits, files, reviews, inline comments and checks.
Branches, tags, labels, deployments and historical issues/PRs are also captured.
Only a manifest with `completed_at` is a finished capture. Failed captures remain
as partial evidence; retry into a new directory. Captures span a time interval,
so compare main/branch/PR heads again before executing changes.

Consult the mapping before any GitHub write. Reuse matched SOTS issues; never
create a duplicate because a destination issue is closed. Leave parked issues
closed during rehearsal. Summarise claims with author names and source links;
copied comments and reviews are historical evidence, not native approvals.
Verify assignee access before assigning an account. Preserve existing labels
and assess each of the five triage labels from evidence; `ready-for-agent` on
the migration does not propagate to feature issues.

## Execution and recovery

1. Refresh the inventories. Confirm every source issue, branch tip, tag and PR
   has a mapping or an explicit historical disposition. Record late changes.
2. Retain both repositories' heads/tags and PR heads in isolated recovery refs
   before changing a contribution branch. Use collision-free names and record
   exact SHAs. Keep originals available until destination replacements verify.
3. Review the reconciled main baseline and contribution guidance first. Preserve
   destination-only security, dependencies and CI. Publish through a contributor
   fork; ordinary review and explicit merge authority still apply.
4. Recreate each active contribution individually, preserving original commits,
   initial heads, draft flags and source/discussion links. Add destination issue
   links without copying source `Closes #N` shorthand into the wrong tracker.
   Record each replacement URL immediately so retries reuse it.
5. Resolve conflicts by intended behaviour, preserving audit logging,
   authorisation, CSRF and encryption. Review housing PRs #33, #38 and #43
   together; determine shared choices/schema ordering before integration.
   Review reporting #39 with outcome #40 and tag #32 changes, and edit-note #41
   with #40's outcome fields. A clean merge is only conflict evidence.
6. Run existing application tests and destination quality/security checks for
   the baseline and each changed contribution. Check affected worker workflows
   at 375px with fictional data. Record commands, results and blocked checks.
7. Once operator and maintainer gates are met, record the accepted cutover,
   compare a final inventory, reconcile issue states and triage, verify all
   replacement PRs and main checks, and coordinate authorised source notices.
8. Publish the Slack announcement only after that verification. Retain source
   discussions and hosting dependencies; do not archive or delete them.

Local recovery refs use `refs/migration/issue-39/{source,destination}/` with
`heads/`, `tags/` and `pulls/` namespaces. They are local rehearsal artefacts,
not published backups. Before execution, export them to a retained Git bundle
and verify it with `git bundle verify`; record its location and checksum with
the operator. Restore into a separate checkout and confirm the recorded tips,
rather than resetting a shared branch. Revert reviewed destination changes
through new PRs if necessary; preserve originals and mappings. Do not force-push
main, mirror-push, delete source discussions or interrupt the host to test rollback.

## Slack announcement draft

Hold until verification and agreed cutover. The sender must fill the deployment
facts from operator evidence, and remove these drafting instructions before posting.

> Quick Capture development now lives at https://github.com/Mastek4Good/open-cms.
> Please raise issues there and open PRs from your fork against its main branch.
> Existing contributions and claims are recorded in the migration mapping; check
> it before starting duplicate work. Replacement PRs link to original discussions,
> and unfinished contributions remain drafts. Follow CONTRIBUTING.md and use
> `uv sync --locked` for local development and `uv run pytest -q` for tests.
> The demo remains at [operator-confirmed URL], running [verified full SHA].
> [State the agreed delivery route or accepted temporary gap, owner and review date.]
> Local checks do not mean a change is deployed. Continue using fictional data only.

AI assistance: Codex collected migration evidence, reconciled histories and
adapted the guidance. Results and outstanding gates are recorded here for review.
