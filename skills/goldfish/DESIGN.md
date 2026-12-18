# Design: goldfish

## Decisions

- **A spec built in phases is read one phase at a time**
  (2026-12-18).
  Read as a whole,
  a spec that deliberately leaves parts to later
  is never ready:
  in Claude Code session `8ec1309f` (2026-12-18, the docket ADE spec),
  six readings said "not ready",
  first for parts the spec had left out of scope,
  then for repository state outside it.
  The reading now covers the phase being built,
  and only the open questions it depends on.
  Whether a spec fits its problem
  is `critique-spec`'s question, not this one.
