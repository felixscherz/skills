# Design: tasks

## The idea

A task is one pull request,
sized for the person who reviews it.
I do not mean to review every pull request,
but each must be small enough
that I or a teammate could,
in about thirty minutes of attention.
Larger ones are hard to get merged.
The size limit is mine,
and that makes it worth a skill:
a model slicing on its own
sizes work for itself, not for a reviewer.

## What it leaves out

- **How to build a task.**
  A task says which parts of the spec it delivers
  and how its result is checked,
  never how to build it,
  except where the spec marks a part `NORMATIVE`.
  Like `phases`, it goes back on `14f3316` only for boundaries,
  not for steps.
- **How the tasks are run.**
  Building, stacking, and merging the pull requests
  is left to whoever runs them.
  The skill is standalone on purpose (2026-12-18):
  it says only what a brief holds
  and which branch a task bases on.

## Decisions

- **Tasks live under their phase in the phases document**,
  so one document shows the plan and its state.
- **A building agent follows the `design` skill's "Building from a spec"**,
  with the task as its scope,
  so building a task and building a spec
  share one definition.
