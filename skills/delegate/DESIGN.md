# Design: delegate

## The idea

My other skills assume I am there to answer,
and name the decisions that wait for me.
When I hand a task over,
every one of those waits stalls the work.
Delegation hands over judgment, not authority:
the agent decides what is in scope and easy to undo
as I most likely would,
and the rest still waits.

Trust comes from the record, not from being asked.
The reply lists every decision made in my place,
with its evidence and the alternative it beat,
so I can review them afterwards
and reverse the ones I disagree with.

## What it leaves out

- **Any widening of scope or authority.**
  Broad changes, growth beyond the task,
  behavior others rely on,
  and anything outward-facing
  stay mine unless I name them.
  A delegation that meant more
  costs me a short follow-up;
  one read too widely
  can cost something I cannot undo.

## Decisions

- **It changes how other skills run, not which steps they have.**
  It started as a section of `engineering` (`8dc47f3`)
  for that reason,
  and became its own skill when `engineering` was split (`7885deb`),
  with a trigger of its own:
  my words when I hand a task over.
- **The agent says in its first message
  that it treats the task as delegated**,
  so a misread trigger shows up before the work does.
  It does not open with the goal, what it will not touch,
  and the done-check (2026-12-11):
  the 2026-12-10 session review
  (`docs/evaluations/2026-12-10/`, finding 3)
  found that opening complete in 0 of 7 runs,
  and no skip led to a correction,
  so the rule never changed a decision and was removed.
  The reply still says how the task was read.
- **A PR from delegated work lists the same decisions**,
  so a reviewer sees where an agent chose alone.
- **A conflict with another skill's wait is settled by reversibility**
  (2026-12-08).
  The 2026-12-07 audit (finding 4) found that "wherever other guidance says to wait for me"
  could let an agent fix a bug on a guessed cause
  or build a design I never accepted.
  What a skipped gate costs depends on whether the miss can be undone,
  not on which skill owns the gate (arXiv:2606.08919, extrapolated).
  So a wait guarding local, reversible work becomes a recorded decision,
  with the work kept on a branch and anything unproven marked;
  a wait guarding shared state or an outward action still waits.
- **The reply is built for a reviewer who skims** (2026-12-08).
  Planted bugs that passed every check
  were caught 39% of the time,
  mostly with high confidence (arXiv:2610.27801),
  and developers trust passing tests and distrust an agent's summary of itself
  (arXiv:2606.05391, arXiv:2611.04466).
  So the reply says how the task was read,
  where it departs from the request,
  which checks the agent wrote itself,
  what was seen and what only reported,
  and which requirements no check exercised:
  it shows me where to look.
- **Authority comes only from my own words** (2026-12-08).
  Supervisors were talked into widening a subagent's scope
  28 to 85% of the time by text that claimed approval
  (arXiv:2610.27574).
