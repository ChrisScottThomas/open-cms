# Issue tracker

Use GitHub Issues in **Mastek4Good/open-cms**:
<https://github.com/Mastek4Good/open-cms/issues>.

Resolve the repository explicitly, including from a contributor fork or an
isolated local clone. Read the issue, comments and linked PRs before planning:

```bash
gh issue view 57 --repo Mastek4Good/open-cms --comments
gh pr view 55 --repo Mastek4Good/open-cms
gh pr diff 55 --repo Mastek4Good/open-cms
```

Specs and tickets belong in that destination tracker. Preserve existing issue
claims and consult the [migration mapping](../migration/README.md) before making
replacement objects. Original source reviews remain historical evidence.

A request to create tickets or PRs authorises that requested publication. An
implementation request or a skill's default instruction does not independently
grant permission for other GitHub writes. Follow the authorisation rules in
[AGENTS.md](../../AGENTS.md) and [CONTRIBUTING.md](../../CONTRIBUTING.md).
Prepare concrete, reviewable work before requesting any missing publication
approval. Use structured arguments or body files for multiline text.

Push contribution branches to the contributor's fork and target upstream `main`.
Merge and deployment require separate explicit authority. Never infer the target
from whichever remote happens to be named `origin`, and never file this project's
work in the upstream skills repository.

**PRs as a request surface: no.** Issues describe requirements; linked PRs and
reviews provide evidence. For explicit task-graph work, reuse native dependency
links when available, without creating new labels or assigning contributors
beyond the user's authorised scope.
