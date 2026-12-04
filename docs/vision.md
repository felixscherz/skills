# Vision

Read this before designing a new skill,
and whenever a task raises a question of scope:
whether a skill, a section, or a dependency belongs here at all.
When a change would cross a non-goal
or go beyond the scope,
say which line it crosses and ask me;
do not build it quietly or drop it quietly.

## Purpose

My Agent Skills.
They answer one question:
how do I get good work out of agents
that do most of the work
while I am not looking?
They are built for my own way of working first.
They are public and anyone can install them,
but I do not bend a skill to suit someone else.
Groove is the exception:
it is meant to be adopted by projects on its own.

## Direction

Fewer, smaller skills
that hold only what is about me,
as models get better at the craft.
A skill moves toward a gate, an output shape,
or a workflow I start by name
(`skills/skill-design/references/durability.md`),
and what a better model would do anyway
leaves it.
This is not becoming a library of engineering best practice,
nor a set of team conventions to impose on other repositories.

## Goals

- My workflow is captured and encoded as skills,
  together with pieces of other people's workflows
  that I find interesting.
  Writing a skill down defines a workflow I want to rely on,
  so a skill here is one I would follow myself.
- Every skill installs with the one `npx skills add` command in `README.md`
  and works in Claude Code, Codex, and opencode,
  unless the skill is about a specific tool.
- Groove can be adopted by a project
  that installs no other skill from this repository.

## Non-goals

- **Craft guidance.**
  No skill that mostly explains how to engineer well:
  testing, debugging, type design, review heuristics.
  A better model knows it already,
  and the text turns into noise that competes with what matters.
- **Codebase conventions.**
  No global skill states one team's or repository's habits,
  such as PR templates, branch names, or where specs go.
  They belong in that repository,
  and a global skill would impose them on every other.
- **Keeping old skills.**
  A skill I no longer rely on is retired,
  not kept around or kept up to date.
  The skills here are the workflows I rely on now.

## Scope

- **In:**
  way-of-working skills (gates, output shapes, named workflows),
  `skill-design` and `author-skill` for building skills,
  Groove,
  and tools I use across projects,
  such as `agent-memory`, `agent-workspace`, and `show-me`.
- **Later:**
  skills that orchestrate agents running on their own,
  once I am confident they are needed
  and know well enough what I want from them.
  `software-factory` and `persistent-agent` were retired,
  not ruled out.
- **Out:**
  the non-goals above.

## Trade-offs

- **Small skills over one that routes.**
  Each skill has its own trigger,
  even when that means more skills.
- **Independence over no duplication.**
  When a contract in `skill-contracts.toml` keeps two skills apart,
  restate the material
  rather than depend on the other skill.
- **Portable by default.**
  A skill works in every harness
  unless it is about a specific tool,
  such as `show-me` for Neovim in tmux;
  such a skill says what it needs.
