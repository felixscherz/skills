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
