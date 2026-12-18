# Design: critique-spec

## The idea

A spec can be valid for what it covers
without being ready to build.
`goldfish` asks whether a document is enough to build from,
and read against a whole spec
it keeps finding blockers that are only deferrals.
This skill asks the question I care about while designing:
is this a good answer to the right problem,
and did we miss a better one?

## Decisions

- **Its own skill, not a purpose of `goldfish`** (2026-12-18).
  A goldfish knows only the document,
  on purpose.
  A critic needs to know the field,
  read the code,
  and look for prior art,
  to say what was not considered.
  The two postures do not mix in one reading.
- **A fresh reader**,
  because the session that designed the spec
  defends it without noticing.
- **Readiness to build is out of scope**,
  unless it shows the design cannot work.
  The failure it guards against:
  Claude Code session `8ec1309f` (2026-12-18, the docket ADE spec),
  where six readiness reviews of a valid spec
  each said "not ready".
- **Standalone** (2026-12-18):
  it does not name other review skills,
  so it runs the same wherever it is installed.
