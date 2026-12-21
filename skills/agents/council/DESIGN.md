# Design: council

## The idea

Getting more eyes on something before I act on it:
several read-only agents,
each looking from its own side,
and one merged list that brings me my decisions first.
Reviewing work and brainstorming an idea are the same move:
a brainstorm is a review of an idea
that proposes other ways of doing it.

It started from a session
(2026-12-11, Claude Code, session 31f0ad30-1b43-4aac-a88a-531f26f6165e)
in which three agents challenged a draft of `chief-of-staff`
through three lenses:
failure modes, what a real chief of staff does,
and fit with this repository.
They found an earlier skill of the same name
that the first draft had missed,
and the risks that reshaped the design.

## Where it came from

Council of models and specialist reviewers
were patterns in `orchestrate` until 2026-12-11.
They moved here because they are not about how work is spread,
which is what `orchestrate` is for,
but about getting more eyes on something.

The evidence behind them, as the article
[5 agent orchestration patterns backed by research](https://x.com/googlecloud/status/2123428849262248255)
states it, without naming the studies:

- **Council of models.**
  Combining answers from several models
  scored higher than a single frontier model,
  and a panel of different models
  matched human judgment better than one large judge.
- **Specialist reviewers.**
  In a 1995 study,
  human review teams whose members each looked for a different kind of mistake
  found roughly 35% more mistakes
  than teams sharing one general checklist.
  For LLM judges,
  a team with different roles matched human judgment better than one judge,
  and did worse when all shared one role.

## What it leaves out

- **How each lens does its job.**
  What a security reviewer looks for is craft.
- **The shape of a pull request review.**
  That is `review`.
  A council can look at a pull request,
  but its reply is the merged list here.

## Decisions

- **User-invoked** (2026-12-11).
  I start a council when I want more eyes;
  it does not start on its own.
- **One skill for review, brainstorm, and judgment calls.**
  They share the move and the reply;
  only the lenses and what each agent hands back differ.
- **Lenses fall back to different framings**
  when the harness offers only one model,
  so it works in every harness.
  The session it came from used one model with three framings.
- **Decisions first, nothing changed until I answer.**
  As the council of models brought me its result
  before anything was built on it.
- **Claims are checked before they reach me.**
  In the session it came from,
  the surprising claims
  (an earlier skill, a scope line in the vision)
  were checked in git before they were passed on.
- **Fix rounds are bounded at three**,
  from the specialist reviewers pattern
  and `orchestrate`'s limit on review loops.

## Checking it

Not yet tested beyond the session it came from (2026-12-11).
