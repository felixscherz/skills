# Design: improve-codebase-for-agents

## The idea

Agents are steered mainly by the codebase they work in,
not by the prose they are given.
Checks, test output, types,
and the patterns already in the code
do most of the steering,
so a noisy, flaky, or unclear repository
cannot be made up for with better prompts or skills.

The skill's goal is proposals, not an evaluation:
concrete changes the user can accept or hand to an agent,
each grounded in evidence,
that let agents work in the repository on their own.
The levers it proposes, in the order they hold:
checks that enforce the architecture and the invariants,
ways for agents to verify their own work,
up to a project skill that runs and drives the application,
documentation and systems agents can reach,
and intent written down,
with the non-goals that tell agents what not to do.
None of these is tied to one language;
the references name each ecosystem's tool as an example.

## What it leaves out

- **Design friction in the code.**
  That is `find-friction`.
- **How to write a vision.**
  It points to `vision` instead of keeping its own guidance
  (`2b1a402`).
- **How to write a verification skill.**
  It proposes one and points to `/create-verification-skill`.
- **A score or level for the repository.**
  See the trust ladder below.

## Decisions

- **Proposals, not a report; renamed from `agent-readiness`**
  (2026-12-11).
  The user wanted suggestions for where to improve,
  and "readiness" read as a pass/fail audit.
  The output became ranked proposals,
  each concrete enough to hand to an agent as a task,
  with how to show it works.
- **The trust ladder is dropped** (2026-12-11).
  The skill used to estimate a level from L0 (read-only) to L4
  (merging low-risk changes on evidence),
  up to L2.
  A level is an evaluation,
  which is not the goal,
  and the ladder was never fully worked out.
  It began with a baseline of replayed past tasks,
  dropped in `07de68e` because replaying them was rarely affordable.
- **Invariants are held by tests, not only written down** (2026-12-11).
  A written invariant is rung 2;
  a test that fails when it breaks is rung 1.
- **Access is its own area** (2026-12-11).
  Docs for pinned dependency versions,
  internal service contracts,
  knowledge outside the repository,
  and CI logs, issues, and runtime logs
  decide whether an agent looks things up or guesses,
  and none of the other areas covered them.
- **Proposals are ranked by how often agents hit the problem
  times what it costs** (`9359587`).
- **It owns the `CONTEXT.md` format** (`dc8cce1`),
  moved out of `engineering`,
  because a `CONTEXT.md` is part of making a repository
  easy to find one's way around.
  A `CONTEXT.md` index is preferred
  over instruction files in every directory.
- **Propose by default, change only when asked,
  one proposal per change** (`e925df2`).
