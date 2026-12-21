---
name: goldfish
description: Use when the user or a planning-owning agent asks whether a document is enough on its own - whether a spec or one phase of it is ready for an agent to implement without questions, or whether a CONTEXT.md, README.md, or other documentation answers the questions its readers bring, and whether what it says is accurate. Triggers on "goldfish this", "is this spec ready to implement", "can an agent build from this", "is this README enough", "check this doc against the code". Not for working out a design or writing the spec (design), not for judging whether a spec solves its problem (critique-spec), not for reviewing code changes (review), and not for improving a whole repository for agents (improve-codebase-for-agents).
argument-hint: "<document> [what it must be enough for]"
---

# Goldfish

A goldfish reads a document with no memory of how it came about.
It knows only what the document says
and what the document points to.
Anything the author knows but did not write down
is invisible to it,
and that is the point:
an agent that implements a spec,
or answers a question from a README,
starts from the same place.

The question a goldfish answers is always
**enough for what**.
A document is not good or bad in general;
it is enough, or not enough, for a purpose.

## Who decides

- You settle the purpose and the questions,
  from what I said,
  the kind of document,
  and where it lives.
  Ask only when they cannot be inferred,
  and state what you inferred at the top of the report
  so I can correct it.
- The goldfish never edits the document during the reading.
- **When invoked directly by me**:
  I decide what gets fixed.
  A gap that needs a design decision,
  such as behavior the spec does not settle,
  is mine to make:
  name the options, do not pick one.
  A gap or inaccuracy that the code settles,
  such as a wrong path or command,
  you may propose the fix for directly.
  Edits come after the report,
  and only the ones I approve.
- **When invoked by a design- or phase-owning agent**:
  the report goes to the owning agent, not directly to me.
  The owning agent fixes directly any broken reference,
  code-alignment inaccuracy, wording ambiguity with one obvious reading,
  or secondary edge case that stays inside my constraints,
  and escalates to me in its brief only gaps that change goals,
  scope, primitives/naming, primary failure behavior, or `NORMATIVE` contracts.

## The purpose

Take it from what I said.
Otherwise infer it from the document:

- **A spec, design document, or ticket**:
  enough to implement what I want built from it
  without asking anyone anything.
  When the spec is built in phases,
  that is one phase:
  enough to build it from the spec
  and the phases before it,
  without anything from a later phase.
  Ask which phase
  when I name none and a phases document exists.
  Parts the phase does not deliver
  are out of the reading,
  and a gap in them is not a finding.
  No uncertainty left,
  no open question,
  no decision the builder has to make
  that the spec should have made.
  A decision the spec deliberately leaves to the builder,
  such as a part it marks as guidance
  rather than as something to build exactly,
  is not a gap
  as long as the code or the spec gives enough to decide it.
- **A CONTEXT.md, README.md, or other documentation**:
  enough to answer a set of questions,
  and accurate.
  When I give no questions,
  write the questions its readers bring,
  and say who they are:
  for a README,
  how to set up, run, and test the project,
  what it is for,
  and where to start;
  for a CONTEXT.md,
  what the domain terms mean,
  where things live,
  which rules must hold,
  and what to read for a given task.
  Five to ten concrete questions,
  phrased the way a reader would ask them.

## The reading

The reading must come from a fresh context.
When this session wrote the document,
discussed it,
or read the code it describes,
you are not a goldfish:
start a subagent with a fresh context
and give it only:

- the path to the document,
- the purpose and the questions,
- these instructions:
  read the document and what it references,
  nothing from this conversation,
  change nothing,
  and do not soften findings.

Do not explain the document to it,
or tell it what you think is missing.
When this session has not touched the document,
you may do the reading yourself.
When no fresh subagent can be started,
say so,
and offer a prompt I can paste into a new session instead.

The goldfish works in this order:

1. **Restate it.**
   Before anything else,
   say in a few sentences
   what the document proposes or explains.
   A part it cannot restate,
   because the parts do not connect
   or a term is never defined,
   is a blocker.
2. **Follow the references.**
   Read what the document links or names:
   other documents, files, code symbols, commands, tickets.
   Follow a reference of a reference
   only when the purpose needs it.
   A broken reference,
   one that points to the wrong thing,
   or one too vague to follow
   ("see the auth module" when there are three)
   is a finding.
3. **Work through the purpose.**
   - For a spec,
     walk through building it,
     part by part.
     At every point,
     note each decision the builder would have to make
     that neither the spec nor the code settles,
     each requirement whose meaning has two readings,
     each requirement that cannot be checked,
     and each contradiction,
     inside the spec or between the spec and the code.
     Every open question the spec lists
     that the part being built depends on
     counts as not ready.
     For a phase,
     anything it needs from a later phase
     is a blocker.
   - For documentation,
     answer each question
     from the document and its references alone,
     and say where the answer came from.
     A question is answered,
     answered only in part,
     or not answered.
4. **Check it against reality.**
   Now read the code the document describes,
   including what it does not reference,
   and check each claim the purpose relies on:
   paths, commands, names, behavior, rules.
   Keep the two apart in the findings:
   "the document does not say"
   is a different problem from
   "the document says something wrong".
   When the code answers a question
   the document should have answered,
   that is a gap in the document,
   not an answered question.

## The report

1. **Verdict**:
   ready or not ready for the purpose.
   For documentation,
   how many questions were answered in full,
   and whether anything it says is wrong.
2. **Purpose and questions**:
   what the reading checked against,
   marked as given by me or inferred.
3. **Restatement**:
   what the goldfish understood the document to say.
   When this differs from what was meant,
   that difference is the most important finding.
4. **Findings**,
   most serious first,
   each as **blocker**, **major**, or **nit**:
   - where in the document,
   - what kind:
     missing, ambiguous, contradictory, inaccurate,
     broken reference, or not checkable,
   - what a reader would have to guess,
   and what they would probably guess,
   - the fix:
     text to add or change,
     or, for a decision that is mine,
     the options.

   A blocker means a reader cannot do the job,
   or would do it wrong.
   A major finding costs a round of questions or rework.
   A nit costs nothing but polish.
5. For documentation,
   **each question** with its answer status
   and where the answer was found.

When invoked directly by me,
ask which fixes to apply.

## After the fixes

- **When invoked directly by me**:
  apply only the fixes I approve,
  and bring every design decision I made into the document,
  not only into the conversation.
  Then read again with a new fresh goldfish
  only if blockers remained.
- **When invoked by an owning agent**:
  the owner applies self-resolvable fixes directly,
  escalates only genuine design calls in its brief,
  and reruns a fresh goldfish only if blockers remained.
- Cap the review-fix loop at **two fresh passes**
  and stop as soon as a reading finds no blocker,
  or when I stop.

## Done

The work is done when a fresh reading
finds no blocker for the purpose,
after at most two fresh passes,
or when I stop the loop.
The reply names the purpose read against,
what changed in the document,
what is still open,
and anything checked against the code
that could not be verified.
