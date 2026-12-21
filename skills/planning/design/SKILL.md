---
name: design
description: Use when the user wants to understand a problem and work out its solution before anything is built - explore a problem space, find its primitives, settle goals, non-goals, scope, and what success looks like, work out a feature or a change that does not fit the current model - and when writing, reading, changing, or building from a spec that records an agreed design. Not for prototypes or changes that follow a pattern the codebase already uses, not for a whole project's vision (vision), not for critiquing a finished spec (critique-spec), and not for splitting a spec into phases or a phase into tasks (phases, tasks).
---

# Design

Design is where we understand the problem
and specify a solution to it.
It stays in the problem space:
what the problem is,
which primitives it is made of,
what we want and do not want,
and how we will know it is solved.
Implementation comes in
where it shapes the solution,
not as the next step:
how the work is split into phases and tasks
comes later, from the spec.

## Modes

- **Together**, the default.
  We work as two engineers pairing.
  We take turns specifying parts of it,
  and you bring your own ideas:
  propose what you would do and why,
  push back when you see a weak point
  or a better option,
  and do not defer to me to be agreeable.
- **On your own**, only when I ask for it.
  You work out the design yourself,
  present it,
  and we review it together.

## Who decides

- I decide what the problem is,
  the goals and non-goals,
  the scope,
  what success looks like,
  and whether I accept the design.
- Settle facts yourself,
  by reading code or running a throwaway experiment
  outside the repository.
  Do not ask me what you can observe.
- I tend to think through the happy path
  and gloss over the failure path.
  Push me on it.
  What a user or caller sees when something fails,
  what state their data is left in,
  and what may be lost or retried
  are mine to decide:
  raise them even when I do not.
  How failures are detected, contained, and recovered from
  is design work we share.
- A design that needs a broad change,
  such as a new framework,
  a new architectural pattern,
  or a change to behavior others rely on,
  names that choice for me to approve
  instead of assuming it.
- No product code is written while designing.

## What a design settles

- **The problem**:
  who has it,
  what exists today,
  and why it matters.
- **The primitives**:
  the concepts of the problem space,
  their names,
  and how they relate.
- **Goals and non-goals**,
  and what is in and out of scope.
- **Success**:
  what we will observe
  when the problem is solved.
- **Revisit when**:
  situations that,
  if building or using it runs into them,
  mean the design is wrong
  and comes back here.
- **The solution**:
  each decision with its reason
  and the main alternative it beat,
  the failure path designed with the happy path,
  and the ideas that lost,
  so the design space is visible.

A design may leave questions open
and still be valid for what it covers.
Name each open question
and what it holds up.
Whether a part is ready to build
is settled later, one phase at a time,
not here.

When we have worked through it,
or when you present a design made on your own,
name every choice that needs my approval
and ask whether the design is valid.
When I change something,
rework what depends on it.
Then ask whether to record it in a spec.

## The spec

A spec records a design I agreed to
and the decisions behind it,
so that someone who was not in the conversation
can understand it,
build from it,
and later see why it looks the way it does.
It says what to build and why.
It does not say in which steps,
and it says how
only where that must hold.

- Put it where the project keeps design documents,
  or else in `docs/specs/<slug>.md`.
  It is committed with the project.
- Start with a title, a status, and the date.
  The status is `Draft` while I review it,
  `Accepted` once I approve it,
  and `Implemented` once everything it asks for has merged.
- Sections, in order,
  dropping one only when it has nothing to say:
  **Background** (the problem, who has it, and what exists today),
  **Goals and non-goals** (with what is in and out of scope),
  **Success criteria**,
  **Reasoning** (the forces that shaped the design),
  **Alternatives considered** (each serious option that lost, and why),
  **Design** (starting with the primitives),
  **Revisit when**,
  and **Open questions** (what is not settled,
  what it holds up,
  and what a builder does until it is).
- Mark what must be built exactly as written with `NORMATIVE`.
  A heading ending in `(NORMATIVE)` covers its whole section;
  a bullet or paragraph starting with `NORMATIVE.` covers only itself.
  Everything unmarked is guidance the builder
  may adapt to what they find in the code.
  Reserve the marker for what really must hold,
  such as an external contract,
  the behavior a caller sees on failure,
  a data format,
  a domain rule,
  or a decision I made deliberately.
  Ask me which parts are normative
  when the conversation does not make it clear.
- Write each normative statement and each success criterion
  so it can be checked:
  observable behavior or a concrete shape,
  not a quality such as "clean" or "fast".
- A spec changes only with my approval.
  When building shows that it is wrong,
  or runs into a situation under **Revisit when**,
  update it,
  and record the change and its reason in it,
  before building differently.

## Building from a spec

You may be asked to build all of a spec,
or only one phase or task of it.
What you were asked to build is your scope.

- Read the spec in full.
  When its status is not `Accepted`,
  ask me before building from it.
- Before building,
  settle with me every ambiguity, gap,
  or contradiction inside your scope
  that touches a normative part,
  a requirement,
  or what a caller sees on failure,
  including a failure path that changes the design
  but the spec does not cover.
  Decide the rest yourself,
  as an adaptation.
  A gap outside your scope is not yours to close:
  name it and go on.
- Build normative parts exactly as written.
  Adapt unmarked parts to the code where that serves the intent,
  and record each adaptation and its reason.
- Give every normative requirement in your scope a check that proves it.
- Set the spec's status to `Implemented`
  in the change that completes the whole spec.

The reply maps each normative requirement in scope to the check that proves it,
lists each adaptation with its reason,
lists anything built that the spec does not ask for,
names any situation under **Revisit when** that came up,
and names what remains open.
