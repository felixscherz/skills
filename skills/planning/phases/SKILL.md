---
name: phases
description: Use when the user wants to plan how a spec gets built in phases - split a spec into phases that each deliver a usable part of it, revise the phases after one is done or the spec changes, or decide what to build first. Triggers on "break this spec into phases", "plan the phases", "how do we build this incrementally", "what is phase one". Not for working out the design itself (design), and not for checking whether a phase is ready to implement (goldfish).
argument-hint: "<spec>"
metadata:
  depends-on: goldfish
---

# Phases

A phase is a vertical slice of a spec
that can be built, used, and checked on its own.
Phases are how a spec meets reality early:
each one ends in something I can run and try,
and what I learn from it
tells us whether the spec is right
before the next phase is built.

You own the phase plan and its readiness checks.
Communicate with me through a concise **Phases Brief**
framed around the model —
which primitives and behaviors become real in each phase
and what each phase tests —
so I keep an overview without reading the full plan or spec.

Phases say what gets built, never how.
A phase names the parts of the spec it delivers;
how to build them is left to whoever builds it,
except where the spec marks a part `NORMATIVE`.
Do not add file layouts or implementation steps
that the spec does not have.

## Who decides

- **You decide** where the phases are cut,
  their dependencies and order,
  and which phases can run in parallel.
- **I decide** what I want to try first
  and whether I accept the phase plan.
  When the spec does not make it clear,
  ask me what I most need to learn early.
- **When slicing or readiness exposes a gap in the spec**:
  - Fix unambiguous, code-settled, or wording gaps directly
    and report them in the brief.
  - Bring to me only gaps that change goals, scope,
    primitives/naming, primary failure behavior, or `NORMATIVE` contracts.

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
  and the phases it depends on alone,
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
  the earlier phases that block it (or `None`).
- **Lets us check**:
  the success criteria,
  assumptions,
  and revisit situations it puts to the test.
- **Done when**:
  what I can do and observe at the end of it.

Every part of the spec is in some phase,
or listed at the end as not planned yet, with why.

## Before a phase is built

Run the `goldfish` skill on the spec and the phases document
with the purpose
"enough to build phase N
from the spec and the phases it depends on,
without anything from a later phase".
You own the findings:
apply self-resolvable spec or phase fixes yourself
(up to two fresh `goldfish` passes, stopping once no blocker remains),
and bring me only genuine design decisions in the brief
before building starts.

## After a phase

When a phase is done,
go through its **Lets us check** with me:
which success criteria held,
which assumptions broke,
and whether a revisit situation came up.
When the spec turns out wrong,
or a revisit situation came up,
update the spec first
(escalating to me if it changes goals, scope,
primitives/naming, or `NORMATIVE` contracts),
then revise the remaining phases
and brief me on what changed.

## Done

The work is done when the phases document is written
and I have accepted it from the **Phases Brief**,
or, after a phase,
when the remaining phases are revised and I have accepted them.

The **Phases Brief** lists:
- each phase in one or two lines:
  which primitives/behaviors become usable,
  what it depends on (and what can run in parallel),
  and what it lets us check;
- any part of the spec in no phase, and why;
- any spec fixes you applied from readiness checks;
- open questions or design decisions waiting on me;
- the path to the phases document.
