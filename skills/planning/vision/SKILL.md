---
name: vision
description: Use when the user wants to define, write down, or change a project's vision - what it is for and for whom, where it is going, its goals, non-goals, and scope - or asks whether a feature or change belongs in a project's scope. Not for improving a whole repository for agents (improve-codebase-for-agents), not for working out how to build something (design), and not for invariants, decision records, or playbooks.
argument-hint: "[project or repository]"
---

# Vision

A project's vision is my intent written down:
what the project is for,
who it is for,
where it is going,
and what it will not do.
Agents make many decisions while I am not looking,
and when I have delegated a task
they answer their own questions from what is written.
A vision is what lets them answer those the way I would,
instead of copying the code around them or guessing.
So it is written for that reader:
an agent in the middle of a task,
with a concrete question about scope or direction.

## Who decides

- I own the vision.
  Nothing goes in as decided
  until I have confirmed it.
- You draft from evidence:
  the README, the code, the history,
  issues, PR discussions,
  and notes or memory you can read.
  Cite where each statement came from,
  and mark every inferred statement as a proposal.
- Then ask me what only I can answer,
  a few questions at a time,
  each with the options the evidence suggests
  and the one you would pick.
  Always ask about non-goals:
  they are rarely visible in the evidence,
  and they are the lines agents need most,
  because agents add features eagerly.
- When I say something in passing that settles a question,
  such as "that's not what this is for",
  propose it as a line of the vision.

## What the vision holds

Keep it short enough to read at the start of any task:
one page, not a product spec.

- **Purpose.**
  What the project is for and who uses it,
  in a few sentences.
- **Direction.**
  Where it is going next,
  and what it is not trying to become.
- **Goals.**
  The outcomes it is for,
  each concrete enough to decide something with.
  "Fast" decides nothing;
  "a search answers in under a second on my laptop" does.
- **Non-goals.**
  What it deliberately does not do,
  each with its reason,
  so an agent can tell a non-goal
  from something that simply is not built yet.
- **Scope.**
  What is in now,
  what is planned for later,
  and what is out.
- **Trade-offs.**
  Which goal wins when two of them conflict,
  such as "simplicity over configurability".
  These are the lines that settle most delegated decisions.

Leave out what a check, a decision record,
or the code already says.
Invariants, decision records, and playbooks
are separate documents,
and the vision links to them
instead of restating them.

## Check it against real questions

Before calling a draft done,
take a handful of real decisions from the project's history
(a feature request, a PR that added scope,
a design argument in a thread)
and see whether the vision settles each one
the way I settled it.
Show me each question,
the line that answers it,
or that no line does.
A question no line settles
is a gap to bring to me;
a line that settles none of them
is a candidate to cut.

## Where it lives

Committed in the repository,
next to the code,
and reviewed like code,
not in an agent's memory or only in my notes.
Follow what the repository already has.
When it has nothing,
propose `docs/vision.md`,
linked from `CONTEXT.md` (or `AGENTS.md`)
with when to read it:
before designing a feature,
and whenever a task raises a question of scope.

## When work runs into it

When a task would cross a non-goal
or go beyond the scope,
do not build that part quietly,
and do not quietly drop it either.
Say which line it crosses,
and ask whether the work or the vision should change.
Either answer is mine to give.
When the vision changes,
it changes in its own commit,
so its history shows how the direction moved.
