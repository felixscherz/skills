---
name: capture-eval
description: Turn a coding session, a fixed bug, or a written deliverable into a reproducible Harbor task for evaluating agents. Use when the user runs /capture-eval, or asks to "capture this as an eval", "make an eval from this session", or "turn this bug into a benchmark task". Not for fixing the bug itself (bug), and not for checking that a running app works (create-verification-skill).
disable-model-invocation: true
metadata:
  depends-on: recall
  opencode/autoinvoke: false
---

# Capture an eval

Something worth testing agents on just happened:
a session that solved a real problem,
a bug that took work to find,
a document I needed.
Capture it as a [Harbor](https://harborframework.com) task,
so any agent can start from the same point
and be graded the same way.
Harbor brings the format, the scaffold, the checks, and the runner;
its docs cover everything about the format.
This skill holds what is specific to capturing.

It needs the `harbor` CLI.
When it is missing,
ask me to install it with `uv tool install harbor`.

## 1. Find the source

The source is the current session,
unless I name another.
Find an earlier session with the `recall` skill.
From the source, pin down:

- the starting state:
  the repository and the commit before the work began;
- what I asked for at the start,
  and the symptom I saw;
- the result:
  the diff that fixed it,
  or the document I accepted;
- how we knew the result was right.

Then pick the mode:
**code** when the result is a change checked by running it,
**prose** when the result is a document graded against criteria.

## 2. Propose, then wait

Before writing any file, show me:

- where the task goes.
  There is no default location:
  ask, unless the context already says.
- `instruction.md` as the agent will read it.
- what the tests check,
  or for prose, the judge criteria.
- what the environment holds.

Wait for my go-ahead.

Write the instruction as the problem looked at the start:
what I asked for and the symptom I saw.
Leave out what the session found on the way,
such as the cause, the files involved, or the approach,
unless I gave it in my first request.
An instruction that carries the answer measures nothing.

## 3. Build

Scaffold with `harbor task init <org>/<name>`
in the location I chose
(`--no-pytest` for prose),
then fill it in:

- **`environment/`** reproduces the starting state:
  the code at the commit before the work,
  with pinned images and dependencies.
- **`solution/solve.sh`** replays the real result:
  it applies the session's diff,
  or writes the document I accepted.
- **`tests/`**, code:
  the behaviour the fix produced,
  including the case that failed at the start,
  plus existing tests that passed before the change
  and must still pass after it.
- **`tests/`**, prose:
  a RewardKit judge TOML
  with 4-6 binary criteria,
  each one thing I would check in the document myself,
  plus programmatic checks where structure can be checked exactly.
  The judge's credentials come from the host
  through `[verifier.env]` with `${VAR}`,
  never written into the task.
- **`task.toml`** records `mode`,
  the source repository, the starting commit,
  and `skill`, the skill the task exercises when there is one,
  under `[metadata]`.
  Tasks that name a skill are the cases
  a run with and without that skill is judged on.

## 4. Done when

```sh
harbor lint <task>                    # no findings
harbor run -p <task> -a oracle        # reward 1
harbor run -p <task> -a nop           # reward 0
```

When the oracle fails,
the task or its tests are wrong, not the solution:
fix them.
When the null agent scores above 0,
the tests check something the agent did not have to do.

For code tasks,
also check that the tests fail
when the result is a constant
(an empty file, a fixed string)
or random output,
by running them once against a `solve.sh` that writes such a result.
Tests that pass on those check the shape,
not the behaviour.

## Report

The task's path,
the instruction,
what the tests check,
the skill it exercises, if any,
and the lint, oracle, null-agent, and constant and random output results with their rewards.
The task may hold code from a private repository:
do not commit or push it without my go-ahead.
