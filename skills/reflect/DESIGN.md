# Design: reflect

## The idea

The next agent starts from the same skills and instructions,
so whatever went wrong in a session
goes wrong again
unless a lesson changes them.
Reflecting turns the lessons of one session
into edits I approve,
each at the narrowest layer that covers it:
the project, a workspace around it,
or my global skills.

## What it leaves out

- **Many sessions at once.**
  That is `session-insights`.
- **Lessons about the craft.**
  How to engineer well does not go into a skill
  (`../skill-design/references/durability.md`).
- **One-offs and details that drift**,
  such as versions and counts.

## Decisions

- **It replaces `reflect-on-engineering`** (`6d3d95e`, `e7a3999`),
  which maintained only the `engineering` skill.
  Once that was split into small skills,
  lessons could land in any skill or instruction file,
  and the hard question became which layer.
- **The narrowest layer wins,
  and the layers stay apart.**
  A global skill that learns one project's conventions
  imposes them everywhere;
  a project that copies global guidance
  has to keep it in step.
- **The layers and skill sources come from a script**
  (`scripts/skill-layers`, reading the `npx skills` lock files).
  Finding them has one correct answer,
  so it is not left to the agent
  (`../skill-design/references/scripts.md`).
- **The source is edited, never the installed copy**,
  which the next update would overwrite.
  A skill from someone else's repository is not edited at all.
- **Every edit waits for my approval**,
  but the agent picks the layer and the file itself
  and says why,
  rather than asking me where a lesson belongs.
- **A lesson from one session stays at the project layer
  unless other sessions show it** (2026-12-08).
  Four papers in `docs/evaluations/2026-12-08/` agree
  that a rule drawn from one case does not transfer:
  rules from one task failed on others (AFTER, arXiv:2606.23127),
  and a preference profile inferred from sessions
  did no better than someone else's (arXiv:2608.10319).
  So the agent looks for the lesson in other sessions with `recall`,
  and every proposal says how many it rests on.
- **Proposals can remove and merge, not only add**,
  and an edit that loosens a gate is named as such,
  since guidance that only grows
  turns into the comprehensive documentation that does not pay off.
- **New skills go to `make-into-a-skill`** (2026-12-08).
  The audit's R6 proposed a mode of `reflect`
  that drafts a project skill from a finished task.
  I chose a separate user-invoked skill instead,
  so `reflect` stays about edits to existing guidance,
  and drafting a skill gets the conditions the research asks for
  in one place.
- **Commits name the source session**,
  by ID and a neutral one-liner,
  so a later change can find the failure a rule came from.
