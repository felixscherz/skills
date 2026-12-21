# Skills

My Agent Skills,
written to work across Claude Code, Codex, and opencode.
Each skill is a directory with a `SKILL.md` under `skills/`,
installed globally with `npx skills` (see `README.md`).
This repository is the source of truth;
the installed copies are overwritten on every update.

Most skills here are tools.
Two groups carry what I think and care about,
and they matter more than the rest:
`skill-design` and my way-of-working skills.
When a change touches one of them,
read its section below
and the skill's `DESIGN.md` first,
and keep the change in line with the idea behind it.

## Read when

- Designing a new skill,
  or when a task raises a question of scope
  (whether a skill, a section, or a dependency belongs here):
  `docs/vision.md`
- Deciding what a skill should say,
  or adding a preference to a way-of-working skill:
  `skills/self-improvement/skill-design/references/durability.md`
- Designing a skill,
  or changing how skills depend on each other or share material:
  the `skill-design` skill
  (`skills/self-improvement/skill-design/SKILL.md`)
- Adding or removing a reference from one skill to another,
  or changing which skills may depend on which:
  declare it in the skill's `metadata.depends-on`,
  keep the contracts in `skill-contracts.toml`,
  and run `scripts/check-skill-deps`
  (`--graph` prints the graph as Mermaid)
- Deciding where a skill lives,
  or making it user-invoked only:
  `skills/self-improvement/skill-design/references/harnesses.md`
- Picking up an unfinished idea for this repository:
  `docs/ideas/`
- Improving a skill,
  or checking how the skills score and what they are missing:
  the latest audit in `docs/evaluations/`
- Checking whether a skill loads when it should,
  or whether a task goes better with it than without,
  by running agents:
  `evals/README.md`

## The core skills

Both answer the question in `docs/vision.md`
from different sides.
The way-of-working skills shape the agent:
they tell it what I want to see
and where it waits for me.
`skill-design` is how I build skills like these,
so that they hold up as they grow and get shared.

### skill-design: skills are a kind of software

`skills/self-improvement/skill-design/`

A skill is a kind of software,
and the ideas I use to design code apply to it:
interfaces, contracts, dependencies,
and one home for each fact.
The idea and the decisions behind it
are in `skills/self-improvement/skill-design/DESIGN.md`.

### My way of working: what I want from agents

`skills/bug/`, `skills/review/`, `skills/planning/design/`,
`skills/planning/critique-spec/`, `skills/planning/phases/`, `skills/agents/delegate/`,
`skills/codebase-health/deepen/`, `skills/codebase-health/find-friction/`, `skills/codebase-health/find-complexity/`,
`skills/cleanup-worktrees/`,
`skills/session/catch-me-up/`, `skills/self-improvement/reflect/`, `skills/self-improvement/make-into-a-skill/`,
`skills/planning/vision/`, `skills/agents/orchestrate/`, `skills/agents/council/`,
`skills/agents/chief-of-staff/`

Small skills,
each with its own trigger,
that hold only what I want to see from agents
and what a better model would still need to be told:
where the agent stops and waits for me,
who decides what,
the shape of what I read at the end,
and the workflows I start by name.
How to engineer well is left to the model,
and the conventions of a codebase are left to that codebase.
They replace `engineering`,
one large package of playbooks and principles,
split along the durability test
in `skills/self-improvement/skill-design/references/durability.md`.

- `bug`: a diagnosis proven by a reproduction before any fix,
  then a failing test first.
- `review`: a review that states the intent first,
  treats unclear names, bent tests, and weakened checks as blockers,
  and comes in a fixed shape;
  and acting on feedback as claims to check.
- `design`: the agent owns the design and its spec
  under my constraints, runs a fresh critique before briefing me,
  and communicates through Markdown briefs
  that keep primitives and naming front and center;
  a spec with `NORMATIVE` parts is the hand-off to whoever builds it.
- `critique-spec`: a fresh reader judges a spec against its problem
  and the design space it left unexplored,
  reporting to the design owner in an automated pass or to me standalone.
- `phases`: the agent cuts a spec into usable vertical phases
  I can try and learn from,
  runs `goldfish` readiness passes and fixes minor gaps itself,
  and briefs me on what each phase makes real and tests.
- `delegate`: which decisions an agent takes in my place
  when I hand a task over,
  and how it reports them so I can reverse them.
- `catch-me-up`: when I come back,
  why the session started, where it stands,
  and every decision waiting on me,
  in a shape I can answer from the reply alone.
- `reflect`: the lessons of one session
  as edits I approve,
  each at the layer where it holds:
  the project, a workspace around it, or my global skills;
  or, with `note`, my feedback written down for a later reflection.
- `make-into-a-skill`: a task or a recurring situation
  turned into a skill,
  drawn from every session that shows it,
  tested with and without,
  and kept only with my yes.
- `vision`: I own a project's intent;
  the agent drafts it from evidence,
  asks me what only I can answer, non-goals first,
  and checks the draft against decisions I already made.
- `orchestrate`: work spread across agents,
  in parallel or in sequence,
  with my words passed verbatim to every subagent.
- `council`: more eyes on something before I act on it,
  to review work or brainstorm an idea,
  with my decisions first in the reply.
- `chief-of-staff`: a session mode I start by name or require in an agent's role,
  in which the agent I talk to stays free for me
  and background workers do the work.
- `deepen`, `find-friction`, `cleanup-worktrees`:
  workflows I start by name.
- `find-complexity`: hotspots and change coupling from git history,
  which agents may also start.

When a new preference comes up,
apply the durability test before adding it:
it belongs in one of these skills only
when it is about me,
not about the craft or one codebase.
