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
- **Owner-consumer mode and a two-pass cap** (2026-12-21).
  In `8ec1309f`, six consecutive goldfish passes came back to me
  with 2–4 questions each, even on passes 5 and 6 when no blockers remained.
  In `ffa813f5` (2026-12-21), a builder's pre-check surfaced 16 obvious
  wording/code-alignment fixes for my approval.
  When invoked by a design- or phase-owning agent,
  `goldfish` now reports to the owner,
  who fixes unambiguous and code-settled gaps autonomously
  and escalates only genuine design/scope/primitive/normative calls in its brief.
  The loop stops as soon as no blocker remains,
  and is capped at two fresh passes.
  Standalone invocation by me still reports directly to me.
