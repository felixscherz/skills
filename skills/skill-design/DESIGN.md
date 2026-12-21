# Design: skill-design

## The idea

A skill is more than a markdown file.
It is a kind of software,
and the ideas I use to design code apply to it:
interfaces and implementations,
contracts,
dependencies,
and one home for each fact.
This is where I write down how I want to think about skills,
and how I want agents to think about them,
once they stop being single files:
skills that come as a package,
reference each other,
depend on each other,
or run for people and machines
where the tools and paths differ.

- A skill is designed around the situation that should load it.
  Its description is that situation written down,
  with its boundaries against neighbouring skills
  (`references/triggers.md`).
- A skill holds what a much better model
  would still need to be told:
  what is about me,
  not the craft, and not one codebase's conventions
  (`references/durability.md`).
- A skill says what it needs in domain verbs,
  such as "open a merge request",
  and a binding outside the skill says how that is done here
  (`references/interfaces.md`).
- A skill states what it assumes,
  who decides what,
  and when it is done
  (`references/contracts.md`).
- Guidance lives in one skill or reference,
  and every other skill that needs it points there
  instead of keeping a copy
  (`references/shared-material.md`).
- A skill is of a kind that research finds pays off,
  or the user hears why it might not before it is built
  (`references/evidence.md`).
- What a skill was tested with is stated plainly,
  and only a run with and without it,
  on a case it was not written from,
  shows that it helps
  (`references/evaluation.md`).
- A step with one correct answer is a script,
  with an interface an agent can use without reading the source
  (`references/scripts.md`).

It is a collection that grows:
new ideas about skills in general
go here as a new reference,
and `SKILL.md` says when to read each.

## What it leaves out

- **The SKILL.md format.**
  A model knows it;
  only the description needs design,
  and `references/triggers.md` covers it.
- **How this repository installs skills.**
  Its `README.md` and `AGENTS.md` say that.

## Decisions

- **The durability test came with the split of `engineering`**
  (`ed68ea2`, `6d3d95e`).
  It is the line `engineering` was cut along,
  and the test every new preference passes
  before it goes into a way-of-working skill.
- **It loads on its own.**
  It was user-invoked at first;
  now an agent planning or reshaping a skill
  loads it without being asked.
- **It took over `author-skill`'s harness settings**
  when that skill was retired
  (`references/harnesses.md`).
  The rest of `author-skill` repeated this repository's
  `README.md` and `AGENTS.md`,
  or the SKILL.md format a model already knows.
  What survived is a fact about my setup:
  each harness sets behavior such as user-invoked only
  its own way.
- **Skills install flat, without namespace folders.**
  Namespaces were meant to prevent name collisions (`02c8e70`),
  but `npx skills` installs every skill flat,
  so namespaced skills would collide anyway.
  They were dropped the next day (`26b1f2f`),
  and may come back.
- **A workspace's instructions file is a binding** (`0d22482`).
  A workspace's `AGENTS.md` can say how a domain verb is done there,
  so a skill does not need to know.
- **The literature informs which skills get built** (2026-12-07).
  The evaluation of that date gathered research on Agent Skills
  (`docs/evaluations/2026-12-07/research-papers.md`).
  `references/evidence.md` restates the findings on which kinds of skills pay off,
  since the installed skill cannot point into `docs/`.
  The agent pushes back when a planned skill matches a weak kind,
  and I decide;
  it does not drop or reshape the skill on its own.
  The research measures benchmark pass rates,
  so it says little about skills that are about me,
  such as gates and output shapes,
  and the reference says so,
  to keep the durability test from being overruled by a null result.
  Gotchas found in real failures are listed as a kind that pays off;
  whether they become a fourth form in `durability.md`
  touches the Direction in `docs/vision.md` and is still open.
- **A skill is evaluated in three tiers,
  and only the with/without run decides** (2026-12-08).
  The 2026-12-07 audit found that no skill had an evaluation,
  and the follow-up of 2026-12-08
  (`docs/evaluations/2026-12-08/REPORT.md`)
  gathered how to run one:
  a control skill of the same length,
  a case held back from the one the rule came from,
  at least two models,
  and cost recorded with the result.
  Static checks and plan-only probes only point where to look:
  a static score was not tested against outcomes,
  and how much a description echoes its body
  disagreed with human judgement (SkillCT),
  so neither is used as a measure of quality.
  The with/without runner is a script to build, not a skill:
  the benchmark skills were retired on 2026-12-04.
- **Verification is sized to the change, and loops are bounded** (2026-12-08).
  Excessive verification caused more of the runs a skill made costlier
  than any other pattern (arXiv:2608.11888).
  This qualifies the earlier "a check outside the agent pays off":
  one check, the lightest that proves the result.
- **No test is required before integrating; what was tested is stated**
  (2026-12-11).
  The 2026-12-10 session review
  (`docs/evaluations/2026-12-10/`, finding 5, and `lanes/skill-design.md`, finding 2)
  found no with/without run in 22 sessions,
  while agents stated plainly that none had run.
  The rule never changed a decision.
  I chose to keep only the statement
  over a required cheap trial before integrating.
  The three tiers stay as the way to test a skill when I ask for it.
- **A skill names another skill, never a path into it** (2026-12-21).
  Pointing into a neighbour by path, such as `../skill-design/references/triggers.md`,
  was allowed while every skill sat directly under `skills/`.
  Grouping the skills into folders would have broken those paths in the repository
  while the flat installed copies kept working,
  so the two layouts would disagree.
  I chose names only:
  a skill says "the `x` skill's `references/y.md`",
  and `scripts/check-skill-deps` fails on a path into another skill.
