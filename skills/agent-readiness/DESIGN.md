# Design: agent-readiness

## The idea

Agents are steered mainly by the codebase they work in,
not by the prose they are given.
Checks, test output, types,
and the patterns already in the code
do most of the steering,
so a noisy, flaky, or unclear repository
cannot be made up for with better prompts or skills.
This skill finds what in a repository holds agents back
and, when asked, fixes it at the source.

The trust ladder says what the findings are for:
the level of autonomy a repository's health can support,
from read-only investigation up to merging on evidence.
The ladder is my own idea
and not yet fully worked out,
so its levels may still change.

## What it leaves out

- **Design friction in the code.**
  That is `find-friction`.
- **How to write a vision.**
  It points to `vision` instead of keeping its own guidance
  (`2b1a402`).
- **Deciding L3 and L4.**
  Background work and merging on evidence
  depend on a team's risk policy and its review and rollback practice,
  which an assessment of the repository cannot see.

## Decisions

- **The level is estimated, not measured** (`07de68e`).
  It began with a baseline of replayed past tasks;
  replaying them was rarely affordable.
  The estimate names what blocks the next level,
  and the team's experience with agents
  outweighs it.
- **The estimate stops at L2** (`9359587`),
  for the reason above.
- **Findings are ranked by how often they hit times what they cost**
  (`9359587`).
- **It owns the `CONTEXT.md` format** (`dc8cce1`),
  moved out of `engineering`,
  because a `CONTEXT.md` is part of making a repository
  easy to find one's way around.
  A `CONTEXT.md` index is preferred
  over instruction files in every directory.
- **Assess by default, fix only when asked,
  one finding per change** (`e925df2`).
