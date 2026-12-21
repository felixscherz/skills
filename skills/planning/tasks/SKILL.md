---
name: tasks
description: Use when the user wants to slice a phase of a spec, or a spec small enough to build at once, into tasks that each become one pull request, to brief an agent on one such task, or to re-slice tasks that turned out too large. Triggers on "break phase 1 into tasks", "slice this into PRs", "what are the tasks for this phase", "plan the PR stack". Not for splitting a spec into phases (phases), and not for working out the design (design).
argument-hint: "<phases document> <phase>"
metadata:
  depends-on: design
---

# Tasks

A task is one pull request:
a unit of work an agent builds
and a person can review.
Nobody may need more than about thirty minutes
of attention to review it;
beyond that,
a pull request is hard to get merged.
A task is not trivial either:
each one is a step worth reviewing,
since every pull request costs a review.
I do not review every task,
but each must be small enough that I or a teammate could.

Tasks say what gets built, never how.
A task names the parts of the spec it delivers
and how its result is checked.
The agent that builds it chooses how,
building the spec's `NORMATIVE` parts exactly as written.
Do not write implementation steps,
file-by-file plans,
or code into a task.

## Who decides

- You slice the phase,
  and decide the order
  and which tasks can be built at the same time.
- I accept the slicing
  before any task is started.
- A task that needs a decision the spec does not make
  is a gap in the spec,
  and comes to me.

## What each task must be

- **Reviewable in thirty minutes.**
  Estimate the review time.
  A task over it is split;
  a task that is trivial is merged into a neighbour.
- **One concern.**
  Its pull request can be described in a few sentences.
  A refactor the task needs
  is its own task before it.
- **Safe to merge alone.**
  After it merges,
  the main branch builds,
  its checks pass,
  and nothing a user relies on is broken.
- **Checked.**
  It names the check that proves it,
  with one for each normative requirement it delivers.

Tasks that build on one another form a stack,
each pull request based on the one before it.
Tasks that do not can be built side by side.

## Where tasks are written

Under the phase in the phases document,
as a numbered list,
in the order they merge.
For a spec built at once,
write a phases document with a single phase.
Each task has:

- a number and a title,
- **Delivers**: the parts of the spec it builds,
  and what of them it leaves to later tasks,
- **Checked by**: the checks that prove it,
- **Depends on**: the tasks it builds on,
- **Review time**: the estimate,
- **Status**: `Open`, a link to its pull request, or `Merged`.

## Briefing an agent on a task

The brief is all a building agent gets,
so it holds:

- the path to the spec and to the phases document,
  and which task to build,
- that it builds from the spec
  as the `design` skill's "Building from a spec" says,
  with the task as its scope,
- the branch to base its work on:
  the previous task's branch in a stack,
  otherwise the main branch.

Nothing about how to build it
beyond what the spec says.
One task is one branch and one pull request.

## When building shows the slicing is wrong

- A task turns out larger than thirty minutes of review:
  split it,
  update the phases document,
  and tell me.
- A task runs into a gap in the spec,
  or a situation the spec lists under **Revisit when**:
  stop that task and bring it to me.

## Done

The work is done when the tasks are written under the phase
and I have accepted them.
The reply lists the tasks in order
with their review time,
says which can be built side by side,
and names any part of the phase no task delivers.
