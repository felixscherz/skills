---
name: critique-spec
description: Use when the user or a design-owning agent asks to critique or challenge a spec or design document on its own terms - whether it solves the problem it states, whether that is the right problem, whether its primitives, goals, non-goals, and success criteria hold up, and whether promising solutions were left unexplored. Triggers on "critique this spec", "challenge this design", "does this spec solve the problem", "what did we miss in this design". Not for whether a spec or a phase is ready to implement (goldfish), not for working out or changing the design (design), and not for planning how to build it (phases).
argument-hint: "<spec>"
---

# Critique a spec

A critique judges a spec against the problem it sets out to solve,
not against building it.
Whether the spec could be implemented tomorrow
is not the question:
a spec may leave parts open
and still be right for what it covers.
The question is whether it is a good answer
to the right problem,
and whether a better answer was missed.

## Who decides

- The critic never edits the spec during the reading.
- **When invoked directly by me**:
  I decide what changes.
  For a finding that needs a design decision,
  name the options and say which you would pick.
  Changes come after the report,
  and only the ones I approve.
- **When invoked by a design-owning agent**:
  the report goes to the owning agent, not directly to me.
  The owning agent fixes ambiguities, internal contradictions, nits,
  and gaps settled by my constraints or the code on its own,
  and escalates to me in its brief only findings that touch
  the problem framing, goals/non-goals, scope, primitives/naming,
  or real product trade-offs.
- Readiness to build is out of scope.
  Do not report missing commands,
  unnamed files,
  or decisions a builder would have to make,
  unless they show that the design cannot work at all.

## The reading

The critique must come from a fresh context.
When this session wrote the spec,
discussed it,
or worked on the design behind it,
you defend it without noticing:
start a subagent with a fresh context
and give it only the path to the spec
and these instructions,
from "Who decides" to "The report".
When this session has not touched the spec,
you may read it yourself.
When no fresh subagent can be started,
say so,
and offer a prompt I can paste into a new session instead.

The reader may read the code the spec builds on,
and look for prior art and related work outside it.
It works through these,
each against the problem, not against an ideal spec:

1. **The problem.**
   State the problem in your own words,
   apart from the solution.
   A problem that cannot be stated
   without describing the solution
   is a finding.
   Then ask whether it is the real problem
   or a symptom of a deeper one,
   and whose problem it is.
2. **The primitives.**
   Whether the concepts the spec builds on
   fit the problem:
   one that is missing,
   two that are really one,
   one that is an implementation detail
   presented as a concept,
   or a name that is fuzzy or overloaded.
3. **Goals, non-goals, and scope.**
   Whether they hold together,
   whether the design quietly needs something a non-goal rules out,
   and whether a non-goal gives up
   more of the problem than it needs to.
4. **Success.**
   Whether meeting the success criteria
   would show that the problem is solved,
   and whether they could be met
   while the problem stays.
5. **The solution against the problem.**
   Whether each goal is met,
   what the design does that no goal asks for,
   and what a user or caller is left with when a core operation fails.
6. **The design space.**
   Whether the alternatives considered were serious,
   and which promising directions the spec does not consider:
   another set of primitives,
   prior art that solved a similar problem,
   a smaller problem that delivers most of the value,
   or not building it.
7. **Revisit when.**
   Whether the riskiest assumptions
   each have a situation that would send the design back,
   and whether a trigger is one that building or using it would notice.

## The report

1. **Verdict**:
   **sound**, **sound with changes**, or **rethink**,
   with one sentence why.
2. **The problem as understood**:
   the restatement from step 1.
   When it differs from what the spec meant,
   that difference is the most important finding.
3. **Findings**,
   most serious first,
   each as **fundamental**
   (it does not solve the stated problem, or solves another one),
   **major**
   (a primitive, goal, criterion, or decision that should change),
   or **nit**:
   where in the spec,
   what is wrong,
   why it matters for the problem,
   and the fix or the options.
4. **Unexplored directions**:
   each promising approach the spec does not consider,
   what it would change,
   why it might be better,
   and the cheapest way to find out,
   such as a throwaway spike.

When invoked directly by me,
ask which findings and directions to take up.

## Done

- **When invoked directly by me**:
  done when I have the report,
  or after I approve changes and they are applied to the spec with their reason.
  Run another critique only when I ask for one,
  with a new fresh reader.
  The reply names what changed in the spec
  and what I chose to leave as it is.
- **When invoked by a design-owning agent**:
  done when the report is returned to the owner.
  An owner running a critique-fix loop stops
  once no fundamental or major finding remains,
  or after at most **two fresh passes**,
  bringing any unresolved decision to me in its brief.
