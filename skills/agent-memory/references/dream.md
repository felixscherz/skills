# Dreaming

A session the user starts on purpose
("dream on the agent memory", "prune the agent memory")
that goes over the memory as a whole
and asks whether it is true,
non-redundant,
and worth keeping.
Ordinary sessions add notes;
dreaming makes the memory sharper,
so less but better knowledge remains.

The user decides, you do the legwork.
Collect proposals first
and change nothing until the user approves them.

## 1. Pick the scope

Ask, or suggest one:

- **One concern or area**:
  every note with that concern or in that area.
  Deep: read every note.
- **A sweep**:
  the whole memory,
  but only the notes most likely to be wrong or redundant:
  the oldest `last_verified`,
  notes nothing links to,
  and pairs with similar titles.
  Wide and shallow.

## 2. Read the scope

Read every note in scope,
and the notes that link to them
(`grep -rl '<filename>' <root>`).
Keep a running list of the claims each note makes
and where notes overlap or disagree.

## 3. Five moves

- **Verify**:
  check claims against the code in the repositories the notes name.
  Propose a fix for each claim that no longer holds,
  and a new `last_verified` for each note you confirmed.
- **Merge**:
  two notes on the same thing become one.
  Point every link at the surviving note.
- **Link**:
  notes that should know about each other
  but do not link.
  An area that has no link from the entry point.
- **Forget**:
  notes about code that no longer exists,
  answered questions,
  explorations a later decision made pointless,
  and items in `MEMORY.md`'s "Now" that are done.
  Day notes stay:
  they are the record of earlier sessions.
  The git history keeps the rest.
- **Propose direction**:
  look for patterns across explorations, questions, and dead ends,
  such as the same trap hit three times,
  or an area every exploration avoids.
  Propose changes to the direction notes;
  the user decides,
  and only they change direction.

## 4. Propose, then apply

Present the proposals grouped by move,
one line each,
with the notes they touch.
Apply what the user approves
and commit with a message per move
(`dream: merge cache notes`).

## 5. Record the session

Add one line to the entry point's *Dreams* section
(create it if it is missing):
date, scope, and what changed in a few words.
The next dreaming session reads it
to pick a scope that has not been dreamed on for a while.
