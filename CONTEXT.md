# Skills

My Agent Skills,
written to work across Claude Code, Codex, and opencode.
Each skill is a directory with a `SKILL.md` under `skills/`,
installed globally with `npx skills` (see `README.md`).
This repository is the source of truth;
the installed copies are overwritten on every update.

Most skills here are tools.
Three groups carry what I think and care about,
and they matter more than the rest:
`skill-design`, my way-of-working skills, and `groove`.
When a change touches one of them,
read its section below first,
and keep the change in line with the idea behind it.

## Read when

- Designing a new skill,
  or when a task raises a question of scope
  (whether a skill, a section, or a dependency belongs here):
  `docs/vision.md`
- Deciding what a skill should say,
  or adding a preference to a way-of-working skill:
  `skills/skill-design/references/durability.md`
- Designing a skill,
  or changing how skills depend on each other or share material:
  the `skill-design` skill
  (`skills/skill-design/SKILL.md`)
- Adding or removing a reference from one skill to another,
  or changing which skills may depend on which:
  declare it in the skill's `metadata.depends-on`,
  keep the contracts in `skill-contracts.toml`,
  and run `scripts/check-skill-deps`
  (`--graph` prints the graph as Mermaid)
- Authoring or changing any skill:
  the `author-skill` skill
  (`skills/author-skill/SKILL.md`)
- Picking up an unfinished idea for this repository:
  `docs/ideas/`

## The core skills

All three answer the question in `docs/vision.md`
from different sides.
The way-of-working skills shape the agent:
they tell it what I want to see
and where it waits for me.
`groove` shapes the codebase,
so the right decision is the easy one to make there.
`skill-design` is how I build skills like these,
so that they hold up as they grow and get shared.

### skill-design: skills are a kind of software

`skills/skill-design/`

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
- A step with one correct answer is a script,
  with an interface an agent can use without reading the source
  (`references/scripts.md`).

`author-skill` covers the mechanics:
where a skill lives and how its file is shaped.
`skill-design` covers what a skill says
and what it may assume.
New ideas about skills in general go here
as a new reference.

### My way of working: what I want from agents

`skills/bug/`, `skills/review/`, `skills/design/`, `skills/delegate/`,
`skills/deepen/`, `skills/find-friction/`, `skills/cleanup-worktrees/`,
`skills/catch-me-up/`, `skills/reflect/`, `skills/vision/`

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
in `skills/skill-design/references/durability.md`.

- `bug`: a diagnosis proven by a reproduction before any fix,
  then a failing test first,
  and a check against the whole class of mistake.
- `review`: a review that states the intent first,
  treats unclear names, bent tests, and weakened checks as blockers,
  and comes in a fixed shape;
  and acting on feedback as claims to check.
- `design`: I settle requirements, the agent designs,
  and I accept it;
  a spec with `NORMATIVE` parts is the hand-off to whoever builds it.
- `delegate`: which decisions an agent takes in my place
  when I hand a task over,
  and how it reports them so I can reverse them.
- `catch-me-up`: when I come back,
  what changed and every decision waiting on me,
  in a shape I can answer from the reply alone.
- `reflect`: the lessons of one session
  as edits I approve,
  each at the layer where it holds:
  the project, a workspace around it, or my global skills.
- `vision`: I own a project's intent;
  the agent drafts it from evidence,
  asks me what only I can answer, non-goals first,
  and checks the draft against decisions I already made.
- `deepen`, `find-friction`, `cleanup-worktrees`:
  workflows I start by name.

When a new preference comes up,
apply the durability test before adding it:
it belongs in one of these skills only
when it is about me,
not about the craft or one codebase.

### groove: a codebase where the right thing is the easy thing

`skills/groove/`

Experimental.
A way to design Python applications
that AI agents build and maintain.
It starts from a question:
if agents do 95% of the development work,
how do I set up the codebase
so they make the right decisions on their own?
The answer it tries is to put the right decisions
into the structure of the codebase:
one name per concept,
one obvious home for every piece of code,
and every dependency on the outside world
visible in a signature.
As with Lauren Tan's Dune,
the shortcut should be the only correct path.

Groove stands on its own.
A project can adopt it
without any of my workflow skills,
and an agent working there
gets everything Groove asks for from Groove alone.
So Groove depends on none of them,
not even through an optional pointer,
and `skill-contracts.toml` checks that.

Agents take feedback differently from people,
and Groove is built around that:

- **A rule in CI holds,
  a rule in prose drifts.**
  Each agent session reads prose a little differently,
  so every mechanical rule becomes a check
  in one command.
- **Error messages point to the fix.**
  An agent acts on a message right away,
  so every check says how to fix what it found,
  not only what is wrong.
- **Strictness is cheap.**
  A rule that would wear a human down,
  firing again and again,
  costs an agent nothing.
  Groove can be stricter than a team of people would put up with,
  and uses that.
- **Rules graduate.**
  A rule starts as a review question
  and moves into a check
  once it has proved useful
  and a tool can express it.

Its principles are still being tested.
Agents report where a rule was unclear,
cost more than it gave,
or could be checked but is not,
and that feedback shapes the next version.
