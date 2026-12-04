---
name: bug
description: Use when the user brings a bug, an error, a failing test, a production incident, or a regression - an error message, a stack trace, a ticket, logs, or a description of what users saw - and asks what is wrong, why it happened, or to fix it. Covers finding the cause, proving it with a reproduction, and fixing it once the cause is proven. Not for questions about code that works as intended.
---

# Bug

I want to understand why something broke
before anyone fixes it.
A fix without a known cause
patches over the symptom,
and the defect keeps producing failures somewhere else.
So the work has two phases:
first a diagnosis proven by a reproduction,
then the fix.

This holds even when I ask for a fix straight away.
When I already say what the cause is,
check it against the code,
and go to the fix when the code agrees.

## Phase 1: diagnose

Find the cause
and prove it with a reproduction:
a test or a short script
that fails the way the report describes,
for the reason you name.
Read the code at the version that was running,
not only the main branch.

- Do not change product code,
  commit, or open a PR in this phase.
  Keep a reproducing test uncommitted,
  and a script outside the repository.
- Access to running systems is read-only.
  Anything that changes state in a shared environment,
  such as replaying messages,
  restarting a service,
  or writing to a database,
  waits for me.
- When several causes could explain the evidence,
  rule them out one by one,
  and stop when one is left that explains all of it,
  not when the first plausible one appears.
- When the expected behavior is unclear,
  ask me.

Go on to the fix without stopping
when the cause is proven:
a reproducing test fails for the cause you name,
one cause explains all the evidence,
and nothing is left unexplained.
The diagnosis then goes in the final reply.

Stop and give me the diagnosis instead,
and wait for me to accept it,
when any of that does not hold,
or when I asked only what is wrong or why it happened.
The diagnosis holds:

- the symptom,
  and the cause:
  where the bad state is first created,
  as a file and line,
  or the config, data, or system that holds it;
- the chain from cause to symptom,
  with the evidence for each link;
- the reproduction and how to run it;
- the candidate causes you ruled out,
  and what ruled out each;
- what is still unexplained.

When the failure cannot be reproduced,
say so first,
and do not call the cause proven.
Give the most likely cause,
what the evidence does and does not support,
and what would settle it.

## Phase 2: fix

Once the cause is proven,
or I have accepted the diagnosis.

1. The reproduction becomes the failing test.
   Run it and show that it fails for the stated cause.
2. Fix it where the bad state is created or owned,
   not where it becomes visible.
   A guard that only silences the symptom is not a fix.
   When only a mitigation is possible for now,
   call it a mitigation.
3. Look at the other producers and consumers of the same state
   for the same defect.
   Fix the instances that share this cause,
   and report the rest.
4. Fix only the bug:
   no new behavior,
   no cleanup on the side,
   no other bugs found on the way.
   Those become follow-ups.
   When the right fix is bigger than a fix,
   such as a model change or a changed contract,
   or it changes behavior someone relies on,
   bring it to me with the smallest safe fix next to it.
5. Never make the same mistake twice.
   Ask whether the whole class of this mistake
   can be caught automatically,
   with the lightest check that catches it:
   a type that makes it unrepresentable,
   a test,
   a lint rule,
   or a CI step.
   Add it when it is light,
   prove it by introducing a violation and watching it fail,
   and make its failure message say how to fix the problem.
   Propose it instead when it needs new tooling or CI setup.
   When no check can catch it,
   propose a line for the repository's `AGENTS.md`.

The reply states the bug,
the diagnosis above,
the fix and where it sits,
the test output before and after the fix,
and the follow-ups:
other instances,
adjacent bugs,
and the check against the class of mistake.
