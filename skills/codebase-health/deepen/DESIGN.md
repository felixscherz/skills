# Design: deepen

## The idea

A module earns its place
when its interface is much simpler than what it hides,
the deep-module idea from John Ousterhout's
*A Philosophy of Software Design*.
Deepening moves complexity from the callers into the module,
and is judged from the callers' side,
by measures taken before and after,
not by how the module looks inside.

## What it leaves out

- **Changing behavior.**
  Bugs and missing features found on the way
  become follow-ups,
  so the change stays reviewable as a pure restructuring.
- **Refactoring in general.**
  Only the module-interface part
  of `engineering`'s refactor playbook moved here (`acd3f19`).
  Other refactoring is craft the model does without a skill.

## Decisions

- **User-invoked.**
  It is a workflow I start by name,
  not something an agent should begin on its own
  in the middle of other work.
- **I agree what is preserved, and choose the interface.**
  The preserved behavior and the new interface
  are where a deepening goes wrong,
  so both wait for me,
  at one stop rather than two (2026-12-18):
  the preserved behavior and the designs come in one message,
  since I started the workflow by name
  and two waits in a row cost a round-trip.
- **Design it twice.**
  The first interface usually mirrors the current implementation,
  so at least two different ones are sketched as caller code.
- **The pin comes first, on its own branch.**
  Tests that pin the behavior are written against the current code
  and reviewed apart from the move,
  so a reviewer can trust that the move kept the behavior
  without re-deriving it.
  A pinning test whose assertion has to change
  means the behavior is changing, and that comes back to me.
- **Depth is measured.**
  Public names, imports, and the steps a caller must know,
  per job,
  so "deeper" is shown, not claimed.
