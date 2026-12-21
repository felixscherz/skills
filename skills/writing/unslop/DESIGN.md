# Design: unslop

## The idea

A list of the patterns that make text read as machine-written,
and how to fix each,
for any prose a person reads.

## Decisions

- **The description leads with the moments, not with what the skill does**
  (2026-12-11).
  The skill loaded only through `engineering`'s references,
  and after those were removed on 2026-12-04 (`6d3d95e`)
  it loaded in no session,
  while agents wrote public READMEs and a pitch page without it
  (`docs/evaluations/2026-12-10/`, finding 1;
  Claude Code sessions `bc3632f1`, `c2f72b1d`, `4647b33b`, `e07163ae`).
- **Chat replies to me count** (2026-12-11).
  The 2026-12-07 and 2026-12-10 audits left open
  whether the skill covers replies in a session.
  It does: they are prose I read,
  and they are where the tells showed most
  (em dashes in chat replies written before the skill loaded,
  `docs/evaluations/2026-12-10/lanes/unslop.md`, finding 4).
- **A shape another skill sets wins over these rules** (2026-12-18).
  Once chat replies counted,
  unslop met the fixed shapes of `review`, `catch-me-up`, `bug`, and `delegate`:
  "let some mess in" asked to break them,
  and the ban on hyphens as dashes hit `review`'s `**<title>** - path:line`.
  The rules now apply to the prose inside a set shape.
  The ban on parentheses went too:
  the tell is parentheses swapped in for every em dash,
  not parentheses as such.
  This came from a review of the skills for over-caution,
  not from an observed failure.
