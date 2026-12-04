# Design: author-skill

## The idea

It explains how my skill files work on this machine:
where the source lives,
how it gets installed,
and what each harness expects.
Skills serve several harnesses,
and I want them to behave the same in all of them.
So there is one copy of each skill
in a place every harness reads,
and harness-level behavior,
such as whether a skill loads on its own,
is set in each harness's own convention.

## What it leaves out

- **What a skill should say and depend on.**
  That is `skill-design`;
  `author-skill` covers the mechanics.

## Decisions

- **`.agents/skills` is the shared location** (`b466ed3`),
  so every harness reads the same copy.
- **Skills are installed only with `npx skills`** (`26b1f2f`),
  copied from this repository,
  which is the source of truth.
  Installed copies are never edited:
  the next update overwrites them.
- **No namespace folders, for now.**
  Namespaces were meant to prevent name collisions (`02c8e70`),
  but `npx skills` installs every skill flat,
  so namespaced skills would collide anyway.
  They were dropped the next day (`26b1f2f`),
  and skill names must be unique across the repository.
  They may come back.
