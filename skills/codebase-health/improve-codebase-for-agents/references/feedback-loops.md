# Feedback loops

An agent works in a loop:
change, run a check, read the output, change again.
It can only check what it can run and observe,
and every line a check prints is part of its prompt.
So the repository's commands, its tests, and their output
decide most of what the agent gets right,
and most of the context it wastes.

The sections are in order of how much they usually matter.
Each says what good looks like,
how to find out,
and what to propose.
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
Tool and language versions are pinned
(`mise.toml`, `.tool-versions`, `rust-toolchain.toml`, `.python-version`, `.nvmrc`),
and dependencies come from a committed lockfile,
so the setup gives the same result in a sandbox as on a laptop.

**Find out**:

- Follow the documented setup from a fresh clone
  (a new worktree, or a scratch copy without build artefacts).
  Note every step that was missing, manual, or failed.
- Compare the CI config with the documented check command.
  Steps CI runs that the command does not,
  or the reverse, are a finding.
- Look for setup that only works on one person's machine:
  hard-coded paths, an unpinned tool or language version,
  dependencies without a lockfile,
  a global install the docs assume.

**Propose**:
add the command to the task runner the repository already uses
(`make`, `just`, `npm` scripts, `mise`, `uv run`),
pin the toolchain in the file the ecosystem reads,
commit the lockfile,
point CI at the command,
and name it in `AGENTS.md`.

## Tests run without outside access

**Good**:
the check command passes in a sandbox
with no network,
no credentials,
no VPN,
and no shared environment.
Agents often work in exactly such a sandbox or a fresh worktree.
A test it cannot run there is a test it cannot use
to check its own change,
so it guesses, or skips the step.

**Find out**:

- Run the suite with the network off,
  or with no credentials in the environment,
  and list what fails and why.
- Look for tests that reach a cloud account, a shared dev database,
  a staging URL, or an internal service;
  that read secrets from the environment or a local file;
  or that need a service started by hand.
- Check what the docs say a developer must have running
  before the tests pass.

**Propose**:
a fake at the seam where the code reaches out,
a local container started by the test setup
(Testcontainers, a compose file the test command starts),
seeded data the tests create themselves.
Tests that need the real thing go behind a marker,
run in CI with the credentials,
and stay out of the default check command.

## Deterministic tests

**Good**:
the same code gives the same result on every run,
in any order,
on any machine.
A flaky test makes an agent retry,
or "fix" code that was never broken.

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

**Propose**:
inject the clock and the random source,
replace the network with a fake at a seam,
give each test its own state.
A retry is not a fix: it teaches agents
to rerun until green.
If a flaky test cannot be fixed now,
quarantine it visibly with a link to an issue,
and say so in the proposals.

## Tests worth trusting

**Good**:
the tests describe what the code does,
through its public interface,
so they stay green through a refactor
and go red when the behavior breaks.
An agent treats the tests as the spec.
Tests that pin down how the code works instead
break on every change,
and the agent learns to edit the test until it passes,
which is how tests get weakened.

**Find out**:

- Make a small refactor that keeps the behavior,
  such as renaming a private function or inlining a helper,
  in a scratch worktree,
  and count the tests that break.
  Each one is a test of the implementation.
- Look for tests that are mostly mock setup,
  that assert which calls were made rather than what came out,
  or that patch private names.
- Find the code that matters most,
  where the domain rules and money and data live
  and where bugs cluster
  (`git log -i -E --grep="fix|bug" --name-only --format=''`, counted per file),
  and check whether a test fails when you break it.
  Critical code no test covers is a finding:
  there the agent has nothing to check against.

**Propose**:
test through the public interface,
replace mocks of your own code with the real thing
and mocks of the outside world with fakes,
and add behavior tests for the critical paths first.
Large rewrites of a test suite are their own piece of work;
name the worst cases in the proposals
and fix the ones agents touch most.

## Quiet output that keeps what matters

**Good**:
quiet on success.
On failure, the failure is easy to find,
with its location and what was expected against what happened,
and the full diagnostics are one flag away.
Too quiet is as bad as too loud:
output that hides the stack trace or the actual value
sends the agent back to rerun with more detail,
or to guess.

**Find out**:
run the check command and the test suite on a clean checkout,
and count the lines each prints on success.
Look at what fills them:

- progress bars, dots, banners, download logs
- deprecation and runtime warnings from dependencies
- application logging at info or debug level during tests
- the same stack trace printed several times
- `print` statements left in tests

Then break one test on purpose,
and check that the failure is easy to find,
says what was expected and what came out,
and shows where.
Fifty lines for one failing assertion is a finding,
and so is a one-line failure without the values.

**Propose**:
the tool's quiet or summary mode
(`pytest -q`, `--reporter=dot`, `cargo test -q`),
log capture during tests that shows the logs of failing tests only,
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

**Propose**:
fix the warnings,
or, when there are too many for one change,
commit a baseline the check compares against
so the count can only go down,
and name the baseline in the proposals.
Every suppression gets a reason in the same line.

## Seeing a change working

**Good**:
an agent can see what its change does,
not only that the tests pass.
One command starts the application locally
with seeded data
and a way past login in development,
and the docs say how to reach it:
the URL, the endpoint to call,
the CLI invocation,
how to take a screenshot of a page.
When CI fails,
the agent can read why
(`gh run view --log-failed`, `glab ci trace`)
and reproduce the failing step locally with the same command.

**Find out**:

- Start the application from the documented command,
  and try to exercise one feature end to end.
  Note what needed a manual step,
  data you had to create by hand,
  or an account you did not have.
- Open the log of a recent failed CI run.
  Can the failing step be found quickly,
  and does it run locally the same way?

**Propose**:
a seed command or fixture data the run command loads,
a development login or a test user,
and CI steps that call the same commands as local development.
Then a project skill that tells agents
how to launch the application,
drive its features the way a user does,
and capture proof that they work,
so an agent can check a change end to end
without asking anyone.
Propose that the user runs `/create-verification-skill`, which writes one;
when the application is too small for a skill,
a short section in `AGENTS.md` does.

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

**Propose**:
turn the type checker on for the changed code first,
and tighten it module by module.
Express boundaries with the ecosystem's tool
(import-linter, dependency-cruiser, ArchUnit, `cargo-deny`, a test that walks the imports).

## Messages for the project's own rules

**Good**:
every check that enforces a rule of this project,
such as a banned API, an import contract, or a pattern rule,
says what to do instead,
pointing to the right API or document.
Models already know what a standard lint code means;
they cannot know this project's rules.

**Find out**:
plant a violation of each custom rule
and read the message.
A bare rule name with no fix is a finding.

**Propose**:
use each tool's message field
(a banned-API message, an import contract's guidance,
a semgrep `message`, an `echo` in the task runner).

## Fast checks on changed files

**Good**:
a quick check that covers the changed files runs in seconds,
and one test can be run on its own.
This saves time and cost more than context,
so rank it below the sections above.

**Find out**:
time the check command and the test suite,
and look for a way to check changed files only
and to run one test.
If a single test takes more than a few seconds to start,
find out why (container start, full build, migrations).

**Propose**:
a fast target for changed files,
such as a pre-commit hook or a `check-changed` target,
and the command to run one test written down.
