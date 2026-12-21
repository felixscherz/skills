---
name: phases
description: Use when the user wants to plan how a spec gets built in phases - split a spec into phases that each deliver a usable part of it, revise the phases after one is done or the spec changes, or decide what to build first. Triggers on "break this spec into phases", "plan the phases", "how do we build this incrementally", "what is phase one". Not for working out the design itself (design), not for slicing one phase into pull requests (tasks), and not for checking whether a phase is ready to implement (goldfish).
argument-hint: "<spec>"
metadata:
  depends-on: goldfish
---

# Phases

A phase is a part of a spec
that can be built, used, and checked on its own.
Phases are how a spec meets reality early:
each one ends in something I can use,
and what I learn from it
tells us whether the spec is right
before the next phase is built.

Phases say what gets built, never how.
A phase names the parts of the spec it delivers;
how to build them is left to whoever builds it,
except where the spec marks a part `NORMATIVE`.
Do not add designs, file layouts, or steps
that the spec does not have.
When a phase cannot be stated
without a decision the spec does not make,
that is a gap in the spec,
and it comes to me
rather than being settled in the phase.

## Who decides

- You propose the phases,
  where they are cut,
  and their order.
- I accept them,
  and I decide what I want to try first.
  When the spec does not make that clear,
  ask me what I most need to learn early.
- The spec changes only with my approval.

## What each phase must be

- **Usable.**
  It ends in something I can run and try,
  not a layer:
  no phase that is only a data model
  or only an API nobody can call.
- **A test of the spec.**
  It names the success criteria it lets us check,
  and the assumptions and **Revisit when** situations
  it could expose.
  The riskiest assumptions go early.
- **Self-contained.**
  It can be built from the spec
  and the phases before it alone,
  and needs nothing from a later phase.
  A part an early phase needs
  goes into it in the smallest version that serves,
  named as such,
  and a later phase widens it.
- **Inside the spec.**
  It delivers only what the spec asks for.
  When it depends on an open question,
  say so:
  the question must be settled before the phase starts.

## The phases document

Write it next to the spec,
named after it with `-phases`,
such as `docs/specs/spaces-phases.md`,
unless the project keeps such documents elsewhere.
Start with a title,
the path to the spec,
a status (`Draft` until I accept it, then `Accepted`),
and the date.
Then, for each phase, in order:

- **Name and status**:
  `Planned`, `In progress`, or `Done`.
- **Delivers**:
  the parts of the spec it builds,
  by section,
  naming the normative parts among them.
- **Leaves out**:
  what of those parts waits for a later phase.
- **Depends on**:
  the earlier phases it builds on.
- **Lets us check**:
  the success criteria,
  assumptions,
  and revisit situations it puts to the test.
- **Done when**:
  what I can do at the end of it,
  stated so that I can observe it.
- **Tasks**:
  empty until the phase is sliced into tasks.

Every part of the spec is in some phase,
or listed at the end as not planned yet, with why.

## Before a phase is built

Have the `goldfish` skill read the spec and the phases document
with the purpose
"enough to build phase N
from the spec and the phases before it,
without anything from a later phase".
Bring its findings to me
before the phase is sliced into tasks.

## After a phase

When a phase is done,
go through its **Lets us check** with me:
which success criteria held,
which assumptions broke,
and whether a revisit situation came up.
When the spec turns out wrong,
or a revisit situation came up,
the spec is changed first,
with my approval.
Then revise the phases that are left,
and tell me what changed in them.

## Done

The work is done when the phases document is written
and I have accepted it,
or, after a phase,
when the remaining phases are revised and I have accepted them.
The reply lists the phases,
one line each with what it lets us check,
names any part of the spec in no phase,
and names the open questions that hold up a phase.
