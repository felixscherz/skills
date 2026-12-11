# Design: bug

## The idea

I care about understanding why something broke.
A fix without a known cause
patches the symptom,
and the defect keeps failing somewhere else.
So the skill puts a diagnosis proven by a reproduction
before any fix,
and I get the diagnosis in either case:
before the fix when the cause is not proven,
in the final reply when it is.

The diagnosis comes first even when I ask for a fix straight away,
because that is exactly when an agent skips it.
When I name the cause myself,
the agent checks it against the code
instead of taking my word for it,
and goes straight to the fix when the code agrees.

## What it leaves out

- **How to debug.**
  Bisecting, logging, reading stack traces,
  forming hypotheses:
  a better model does these better than a page can say
  (`../skill-design/references/durability.md`).
  The skill keeps only what I want to see from it:
  the causes ruled out,
  and a cause located where the bad state is first created.
- **How to write the test or the check.**
  The skill asks for a failing test first,
  and leaves its form to the agent and the codebase.
- **A check against the whole class of mistake.**
  See the decisions.

## Decisions

- **Diagnosis and fix are one skill**
  (`58972cb`).
  In `engineering` they were two playbooks,
  find-the-cause and fix-a-bug,
  and fixing was a separate task I decided on afterwards.
- **The agent stops after the diagnosis only when the cause is not proven.**
  At first it always stopped and waited for me to accept it.
  What I care about is the reasoning, not the pause:
  when a test fails for the named cause
  and one cause explains all the evidence,
  going on to the fix and explaining the cause at the end
  is enough.
  The stop stays when the cause is uncertain,
  when the failure cannot be reproduced,
  and when I asked only what is wrong.
- **No step for a check against the whole class of mistake**
  (2026-12-11).
  "Never make the same mistake twice" was one of `engineering`'s five tenets,
  and became the last step of the fix when the tenets went (`6d3d95e`).
  The 2026-12-10 session review
  (`docs/evaluations/2026-12-10/`, finding 3)
  found it dropped without a word in 2 of 3 fixes,
  and no skip led to a correction,
  so the rule never changed a decision and was removed.
- **Running systems are read-only during diagnosis.**
  Replaying messages, restarting a service,
  or writing to a database waits for me,
  because a diagnosis must not change
  the shared environment it is reading.
- **The fix stays a fix.**
  No cleanup or new behavior on the side;
  a fix that needs a model change
  or changes behavior someone relies on
  comes to me with the smallest safe fix next to it.
  This keeps the change reviewable as a fix,
  and keeps scope decisions with me.
