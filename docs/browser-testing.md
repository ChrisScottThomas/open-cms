# Phone-width browser checks

The browser suite exercises the existing Flask app in managed, headless Chromium
at **375 × 812 CSS pixels**. It starts an ephemeral loopback HTTP server and uses
a fresh temporary SQLite database and uploads directory for each test. No demo
deployment, personal browser profile, production credentials or real case data
is needed. Authentication, CSRF and application layers remain active.

## Install and run

From the repository root, install the locked development tools and test browser:

```bash
uv sync --locked --group browser
uv run --group browser python -m playwright install chromium
uv run --group browser pytest -c pytest-browser.ini -q
```

On Linux, install Chromium's OS dependencies too; this may need administrator
access. The GitHub runner performs this step automatically:

```bash
uv run --group browser python -m playwright install --with-deps chromium
```

The normal `uv run pytest -q` command still runs the existing Flask/CLI suite.
Browser tests live outside its discovery paths and require their explicit
configuration and dependency group. `uv run` synchronises its selected groups;
always include `--group browser` for browser commands, even after installation.
No type checker is introduced by this work.

To run a focused scenario, watch a visible test browser or inspect a trace:

```bash
uv run --group browser pytest -c pytest-browser.ini -q -k finds_and_updates
uv run --group browser pytest -c pytest-browser.ini --headed -k landing
uv run --group browser python -m playwright show-trace browser-artifacts/<scenario>/trace.zip
```

Replace `<scenario>` with a directory produced by a failed run. Headed mode
needs a desktop session; Linux CI uses headless mode. Traces can contain synthetic
test credentials and submitted fixture content, so keep using fictional data.

## What the tests establish

| Scenario | Observable checks |
| --- | --- |
| Find and edit a case | Real sign-in, home search, case link, JavaScript save and a persisted phone value after reload |
| Public screens | Landing, login and signup render their heading without horizontal overflow |
| Worker screens | Home, active/review lists, new-case form and reports fit the viewport; the mobile menu is reachable |
| Create and navigate | Create a fictional case, open Reports through the mobile menu and download its CSV |

The fixture seeds a normal worker and two fictional cases, including a transcript
that needs review. Each test receives new state. Browser requests outside the
temporary app's origin are rejected. Outbound location/transcription HTTP calls
are replaced at their boundary with deterministic fictional responses; other
outbound application HTTP requests fail. These scenarios do not claim to test a
real transcription host, physical microphone or GPS receiver.

Selected screenshots are saved even on success. Their names and adjacent JSON
metadata identify the checked-out Git revision, dirty-worktree status, viewport
and scenario. A local dirty run is useful debugging evidence, but must not be
presented as proof of the committed revision alone. Failure screenshots and
Playwright traces are retained automatically. The artifact directory is ignored
by Git and replaced at the beginning of the next run; use `--output` to retain
separate runs.

Screenshot creation is not visual approval. A reviewer should inspect the images
for readable text, sensible wrapping, clipped content and comfortable controls.
The assertions check horizontal overflow and selected primary-control bounds,
not every possible overlap or accessibility requirement. There is no pixel-diff
baseline to approve or regenerate.

## Verify the red/green failure path

This test-only option appends an intentionally over-wide element inside the test
browser. It does not alter the Flask app or disable an application control:

```bash
uv run --group browser pytest -c pytest-browser.ini -q -k landing --prove-layout-failure --output browser-artifacts/failure-proof
```

Expect a non-zero exit, a `Horizontal overflow` assertion, a review screenshot,
a failure screenshot and `trace.zip`. Run the same scenario without the option
to confirm green behaviour. This is a diagnostic exercise, not a passing test to
hide with retries or ignored exit codes.

## GitHub Actions

**CI** calls **Mobile browser checks** for PRs outside the documentation-only
allowlist. The browser workflow also runs on pushes to `main`. It uses the same
locked group, configuration and command as local development. The artifact name
includes the actual checked-out SHA, viewport, run ID and attempt. Actions keeps
artifacts for 14 days and uploads them after failed tests too.

After the workflow exists on the default branch, maintainers can select
**Actions → Mobile browser checks → Run workflow**. Choose the workflow branch;
the optional **ref** field selects the code revision to test, such as a commit
SHA or `refs/pull/42/merge`. Leave it empty to test the selected branch. The
**prove_layout_failure** option deliberately runs the failing landing-page probe
so artifact upload can be verified. It defaults to false.

Record the run link, tested SHA and any reviewed screenshots on the PR. Do not
carry a green run from an older revision forward as new evidence. Manual dispatch
and failing-run artifact upload still need an actual Actions run to establish
that the published workflow works; local YAML validation is not that evidence.

## Extend and troubleshoot

Add a scenario at the browser/UI seam in the browser test module. Use roles and
accessible labels, fictional fixtures and the existing `sign_in` and `capture`
fixtures. Observe the saved result through the UI rather than querying tables.
Use normal Playwright waiting/assertions, not fixed page-load sleeps. The server
fixture waits for a successful local HTTP response and closes its server and
database even when a test fails.

- **Executable missing:** repeat the managed Chromium install after changing
  Playwright versions. This suite does not use your installed Chrome channel.
- **Unknown browser CLI options:** include `--group browser` and the dedicated
  config; verify the locked dependencies synchronised successfully.
- **Linux browser launch fails:** install OS dependencies with `--with-deps`.
- **Unexpected external request:** inspect the failing URL and fixture boundary.
  Do not solve it by pointing the tests at a live service or adding real secrets.
- **Changed text or markup:** inspect the accessible browser state and the feature
  requirement. Update a test when intended behaviour changed; do not weaken it
  simply to restore green checks.

Only managed Chromium on the exercised host/runner is verified. Other browser
engines and operating systems need their own recorded run; no exhaustive device
matrix is implied.

## Short real-phone review

For substantial UI changes, the contributor records the device/browser, revision,
checks performed and remaining limitations on the PR; the reviewer checks that
evidence alongside the browser artifacts:

- Read and scroll the changed screens in portrait; inspect wrapping and controls.
- Open the on-screen keyboard and confirm the active input and save control stay
  reachable; try the relevant touch interactions.
- Where affected, check microphone/location permissions and recovery from denial
  using fictional inputs and the agreed private transcription setup.
- Describe anything not exercised. Desktop emulation does not prove real keyboard,
  touch comfort, permission prompts, audio capture or GPS behaviour.

This suite does not implement feature drafts, establish live-data readiness or
resolve the pre-existing missing Docker CI job described by ADR-010.
