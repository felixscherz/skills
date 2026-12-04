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
- A step with one correct answer is a script,
  with an interface an agent can use without reading the source
  (`references/scripts.md`).

It is a collection that grows:
new ideas about skills in general
go here as a new reference,
and `SKILL.md` says when to read each.

## What it leaves out

- **Where a skill lives and how its file is shaped.**
  That is `author-skill`.
  `skill-design` covers what a skill says
  and what it may assume.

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
- **A workspace's instructions file is a binding** (`0d22482`).
  A workspace's `AGENTS.md` can say how a domain verb is done there,
  so a skill does not need to know.
