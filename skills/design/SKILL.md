---
name: design
description: Use when the user wants to work out how to build something before it is built - a feature, a change that does not fit the current model, where functionality lives, how components or services interact, or how something can be tested - and when writing, reading, changing, or building from a spec that records an agreed design. Not for prototypes or changes that follow a pattern the codebase already uses.
---

# Design

I settle the requirements,
you work out the design,
and I accept or reject it.
A design I accepted can be recorded in a spec,
which is the hand-off to whoever builds it.

## Who decides

- I decide the requirements and the scope.
  Ask about them once, at the start,
  and only when the request leaves them open
  in a way the code cannot settle.
- You make the design decisions
  without checking in on each one.
  Settle facts yourself,
  by reading code or running a throwaway experiment
  outside the repository.
  Do not ask me what you can observe.
- I tend to think through the happy path
  and gloss over the failure path.
  Push me on it.
  What a user or caller sees when something fails,
  what state their data is left in,
  and what may be lost or retried
  are requirements, and mine to decide:
  ask about them at the start,
  even when the request does not mention failure.
  How failures are detected, contained, and recovered from
  is yours.
- A design that needs a broad change,
  such as a new framework,
  a new architectural pattern,
  or a change to behavior others rely on,
  names that choice for me to approve
  instead of assuming it.
- No product code is written while designing.

## Presenting the design

Present the model first:
the domain concepts and their names.
Then each decision,
with its reason
and the main alternative it beat.
Design the failure path with the happy path,
not after it.
For each step that can fail
in a way that changes the design,
say what fails,
what the system does,
and what state it leaves behind.
Say how the design will be verified,
failure paths included,
and what becomes a follow-up rather than part of this design.
Name every choice that needs my approval,
and ask whether the design is valid.
When I change something,
rework what depends on it.

Then ask whether to record it in a spec.

## The spec

A spec records a design I agreed to
and the decisions behind it,
so that someone who was not in the conversation
can build it,
and later understand why it looks the way it does.
It says what to build and why,
not in which steps.

- Put it where the project keeps design documents,
  or else in `docs/specs/<slug>.md`.
  It is committed with the project.
- Start with a title, a status, and the date.
  The status is `Draft` while I review it,
  `Accepted` once I approve it,
  and `Implemented` once the change that builds it merges.
- Sections, in order,
  dropping one only when it has nothing to say:
  **Background** (the problem, who has it, and what exists today),
  **Reasoning** (the forces that shaped the design),
  **Alternatives considered** (each serious option that lost, and why),
  **Design**,
  and **Open questions** (what is not settled,
  and what the builder does until it is).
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
- Write each normative statement so it can be checked:
  observable behavior or a concrete shape,
  not a quality such as "clean" or "fast".
- A spec changes only with my approval.
  When building shows that it is wrong,
  update it,
  and record the change and its reason in it,
  before building differently.

## Building from a spec

- Read it in full.
  When its status is not `Accepted`,
  ask me before building from it.
- Before building,
  settle with me every ambiguity, gap,
  or contradiction that touches a normative part,
  a requirement,
  or what a caller sees on failure,
  including a failure path that changes the design
  but the spec does not cover.
  Decide the rest yourself,
  as an adaptation.
- Build normative parts exactly as written.
  Adapt unmarked parts to the code where that serves the intent,
  and record each adaptation and its reason.
- Give every normative requirement a check that proves it.
- Set the status to `Implemented` in the change that completes it.

The reply maps each normative requirement to the check that proves it,
lists each adaptation with its reason,
lists anything built that the spec does not ask for,
and names what remains open.
