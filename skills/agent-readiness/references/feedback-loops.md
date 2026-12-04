# Feedback loops

An agent works in a loop:
change, run a check, read the output, change again.
Every line a check prints is part of the agent's prompt,
and it acts on each one.
So the repository's commands and their output
decide most of what the agent gets right,
and most of the context it wastes.

Work through the sections in order.
Each says what good looks like,
how to find out,
and how to fix what you find.
Run the commands for real:
a finding comes from what they did,
not from what the config suggests they would do.

## One command each to set up, test, and run

**Good**:
a fresh clone becomes a working checkout with one documented command,
one command runs every check CI runs,
and one command starts the application.
`AGENTS.md` or the README names them.
CI runs the same check command,
so local and CI results cannot diverge.

**Find out**:

- Follow the documented setup from a fresh clone
  (a new worktree, or a scratch copy without build artefacts).
  Note every step that was missing, manual, or failed.
- Compare the CI config with the documented check command.
  Steps CI runs that the command does not,
  or the reverse, are a finding.
- Look for setup that only works on one person's machine:
  hard-coded paths, an unpinned tool version,
  a secret or service the docs do not mention.

**Fix**:
add the command to the task runner the repository already uses
(`make`, `just`, `npm` scripts, `mise`, `uv run`),
point CI at it,
and name it in `AGENTS.md`.

## Fast checks first

**Good**:
a quick check that covers the changed files runs in seconds,
and the full suite runs in CI.

**Find out**:
time the check command and the test suite.
Look for a way to run checks on changed files only,
or a single test file.
If a single test takes more than a few seconds to start,
find out why (container start, full build, migrations).

**Fix**:
a fast target for changed files,
such as a pre-commit hook or a `check-changed` target,
and the command to run one test written down.

## Quiet output

**Good**:
quiet on success.
On failure, one line per problem
with its location and what was expected against what happened,
and the full diagnostics available on request.

**Find out**:
run the check command and the test suite on a clean checkout,
and count the lines each prints on success.
Look at what fills them:

- progress bars, dots, banners, download logs
- deprecation and runtime warnings from dependencies
- application logging at info or debug level during tests
- the same stack trace printed several times
- `print` statements left in tests

Then break one test on purpose
and check that the failure is easy to find
and says what was expected.
Fifty lines for one failing assertion is a finding.

**Fix**:
the tool's quiet or summary mode
(`pytest -q`, `--reporter=dot`, `cargo test -q`),
log capture during tests,
filtering known third-party warnings in config with a reason next to each,
a flag for the verbose output.
Never hide failures,
and never change the exit status.

## Zero-baseline warnings

**Good**:
the linter, the type checker, the compiler, and the tests
print no warnings on a clean checkout,
so any warning is one the agent caused.

**Find out**:
count the warnings each tool prints on a clean checkout,
and the inline suppressions (`noqa`, `type: ignore`, `eslint-disable`, `#[allow(...)]`, `@ts-ignore`),
noting how many come without a reason.

**Fix**:
fix the warnings,
or, when there are too many for one change,
commit a baseline the check compares against
so the count can only go down,
and name the baseline in the report.
Every suppression gets a reason in the same line.

## Deterministic tests

**Good**:
the same code gives the same result on every run,
in any order,
on any machine.

**Find out**:

- Run the suite several times,
  and in random order if the runner supports it
  (`pytest -p randomly`, `--shuffle`).
  A test that changes result between runs is flaky.
  Record which tests and how often.
- Search the history for flakiness:
  `git log -i -E --grep="flaky|flake|retry|intermittent|race" --oneline`.
- Look for retry wrappers and markers
  (`@flaky`, `pytest-rerunfailures`, `retry:` in CI),
  skipped or quarantined tests,
  and sleeps used to wait for something.
- Look for the usual causes:
  the current time, randomness without a seed,
  network calls, shared state between tests,
  test order, timezones and locales, parallel runs sharing a resource.

**Fix**:
inject the clock and the random source,
replace the network with a fake at a seam,
give each test its own state.
A retry is not a fix: it teaches agents
to rerun until green.
If a flaky test cannot be fixed now,
quarantine it visibly with a link to an issue,
and say so in the report.

## Errors say how to fix them

**Good**:
every check failure and every error the application raises
says what went wrong and what to do about it,
pointing to the right API or document.

**Find out**:
plant a typical violation for each custom rule
and read the message.
Read a sample of the exceptions the code raises.
A bare rule code, or `invalid value`, is a finding.

**Fix**:
use each tool's message field
(a banned-API message, an import contract's guidance,
a semgrep `message`, an `echo` in the task runner),
and rewrite exception messages to name the fix.

## Types and architecture checks

**Good**:
the type checker runs in the check command and covers the code agents change,
and the rules about which module may use which
are a check, not a convention.

**Find out**:
is there a type checker, how strict is it,
and how much of the code does it skip?
Are the layers or module boundaries
written down anywhere a tool reads?
Look for imports that cross a boundary the docs describe;
each one is a rule nobody checks.

**Fix**:
turn the type checker on for the changed code first,
and tighten it module by module.
Express boundaries with the ecosystem's tool
(import-linter, dependency-cruiser, ArchUnit, `cargo-deny`, a test that walks the imports).

## Repeated review comments

**Good**:
a comment that keeps coming up in review
has become a check.

**Find out**:
read the review comments on the last few dozen merged PRs
(`gh pr list --state merged`, then `gh api` for the comments),
and group them.
Any group of three or more
that a tool could check is a finding at rung 1.

## Where the code itself is the problem

Brittle architecture,
inconsistent patterns,
and two ways to do the same thing
hold agents back as much as noisy output:
agents copy what they see.
Record what you notice in passing,
with an example,
but finding design friction in the code
is a separate piece of work.
Name it in the report as a follow-up
rather than surveying the code here.
