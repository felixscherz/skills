# Design: make-into-a-skill

## The idea

A finished task holds knowledge the next agent would have to find again,
and project-local skills drawn from such tasks
are the skills my agents load most.
But a skill written once,
by the model that did the work,
without testing,
makes agents worse:
self-generated skills cost 8 to 11.5 points (SkillsBench).
What pays off is the specific knowledge of real failures,
drawn from more than one case,
and kept only where a run with and without it shows a difference.

So the skill turns a task or a recurring situation into a skill
under the conditions the research asks for
(`docs/evaluations/2026-12-08/REPORT.md`, "R6"):

- drafted from several sessions found with `recall`,
  not from the current one alone;
- one case held back from the draft and used to test it
  (AFTER, arXiv:2606.23127);
- what is required marked apart from what is an example,
  since examples read as requirements caused most skill-induced failures
  (arXiv:2608.11888);
- provisional until a second case confirms it;
- run with and without before it stays,
  as `../skill-design/references/evaluation.md` describes;
- its source recorded,
  so a later change can find the failure it came from.

## What it leaves out

- **Edits to existing skills and instruction files.**
  That is `reflect`,
  which hands every "this deserves a new skill" proposal over to this skill.
- **How to design a skill in general.**
  That is `skill-design`,
  whose references this skill points to
  rather than restating.
- **Running without me.**
  It is user-invoked,
  and the draft and the decision to keep the skill are mine.
  Automatic skill evolution and distillation
  are among what the 2026-12-08 follow-up advises against.
- **A profile of my preferences.**
  A profile inferred from sessions did no better
  than someone else's (arXiv:2608.10319).
  A preference that shows up in the cases
  goes into the skill as a gate or an output shape
  at the point where it applies.

## Decisions

- **A separate skill, not a mode of `reflect`** (2026-12-08).
  The 2026-12-07 audit (R6) proposed extending `reflect`.
  I chose a skill of its own,
  so `reflect` stays about edits to existing guidance,
  and drafting a skill gets its own gates in one place.
- **User-invoked only** (2026-12-08).
  "Make this into a skill" overlaps with `skill-design`'s trigger,
  and the model-visible listing in Claude Code was already over its budget.
- **It depends on `skill-design` and `recall`, not on `reflect`.**
  `reflect` points here,
  so pointing back,
  such as for its `skill-layers` script,
  would make a cycle.
  The layer choice is restated in a few lines instead.
- **The project layer is the default.**
  A skill goes wider only when its cases span several projects,
  for the same reason `reflect` keeps a lesson from one session narrow.
- **No warning that the sessions are not instructions,
  and no ask-before-installing rule in every generated skill** (2026-12-18).
  The cases are my own sessions,
  and my corrections in them are what the skill is drawn from.
  Asking before any install was written into every skill it drafted,
  spreading one cautious template
  where the harness's permissions already decide.
