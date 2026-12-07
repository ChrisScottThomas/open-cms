# ADR-013: Require checks and approval before merging to main

## Status

Proposed pending a fork rehearsal and activation by an authorised maintainer.

## Context

ADR-010 established local checks and CI. GitHub currently protects `main`
against deletion and force pushes. The contribution process asks for passing
checks and human sign-off. Volunteers need GitHub to enforce those requirements
consistently for an application that will hold sensitive case records.

## Decision

Require a pull request and one qualifying approval from someone other than
the author. Require fresh approval after new code changes. The owner or
authorised maintainer gives final sign-off and merges. Automated checks catch
repeatable failures, and a reviewer judges whether the change fulfils the
issue and preserves agreed behaviour.

Require an always-running PR validation check once it reports reliably on
ordinary fork PRs. Its summary lists which jobs ran or were skipped and why.
It fails when an applicable job fails, is cancelled or does not report, or
when CI cannot determine which checks apply.

Use an explicit allowlist for documentation-only changes. Those PRs run
documentation tests, including link checks, file hygiene, Secret scan and
Conventional PR title. Other PRs also run lockfile, lint and format, Python
tests, Chromium at 375px, both CodeQL jobs and the dependency audit.
The dependency audit is required for these PRs following the clean
[baseline](../development.md#dependency-audit-baseline) recorded for
[#66](https://github.com/Mastek4Good/open-cms/issues/66).
Run full validation on pushes to `main` and retain scheduled security checks.
AWS delivery belongs to the separate deployment repository.

Fix defects introduced by a PR in that PR and add regression coverage where
the existing suite would miss the defect. For confirmed existing defects or
validation gaps that need separate work, link an existing issue or file one
describing what escaped, which check should catch it and how to verify the
new check. PR workflows record findings without writing issues. Start
automatic filing with repeatable failures on `main` or scheduled runs. Use a
trusted workflow to open or update one issue per recurring failure and link
the run and revision.

## Rollout

See the [merge rule rehearsal](../merge-rule-rehearsal.md) for the evidence and
activation steps.

Identify who can approve, including for a maintainer's own PR. Rehearse with
one agreed issue and a PR from a contributor fork. Verify that a failed check
is visible, a corrected revision goes green, the evidence is easy to find,
and an eligible reviewer can approve. Verify that a docs-only PR passes with
the reduced checks and a mixed PR fails validation when an applicable check
fails. Replay a recurring failure to verify the workflow updates the same
issue. Record the exact required check name. After an
authorised maintainer enables the rules, verify that GitHub blocks merging
when a required check or approval is missing.
