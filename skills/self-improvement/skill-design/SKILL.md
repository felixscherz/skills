---
name: skill-design
description: How to design what an Agent Skill says and depends on, beyond its file format. Use when planning a new skill or reshaping an existing one - deciding whether it is worth building at all, checking whether it helps or can be retired, what deserves to be its own skill and what its description should trigger on, moving deterministic steps into scripts, stating what the skill assumes, who decides what, and when it is done, sharing material across skills, making a skill work when the tools, services, or paths it needs differ between users, machines, repositories, or teams, or deciding where a skill lives and making it behave the same in every harness, such as making it user-invoked only.
---

# Designing skills

This skill covers what a skill should say,
what it may assume about the world it runs in,
and how it behaves the same in every harness.
It is a collection of design guidance
that grows over time:
each topic lives in its own reference,
and this file says when to read it.

## Topics

- **Deciding
  whether something is its own skill,
  and writing its description** - read `references/triggers.md`.
  A skill is designed around the situation that should load it;
  the description is that situation written down,
  with its boundaries against neighbouring skills.
- **Deciding what a skill should say at all,
  so it stays useful as models get better** -
  read `references/durability.md`.
  Keep what is about the user:
  gates, output shapes, and named workflows.
  Leave out the craft a better model already knows,
  and leave codebase conventions to the codebase.
- **Checking whether a planned skill,
  or a section added to one,
  is of a kind that pays off** -
  read `references/evidence.md`.
  Research finds most skills change nothing
  and some make the agent worse;
  when a plan matches a weak kind,
  push back and let the user decide.
- **Checking whether a skill helps,
  before keeping it,
  after revising it,
  or before retiring it** -
  read `references/evaluation.md`.
  No run is required before a change is integrated.
  Say plainly what was tested and what was not.
- **A step has one correct answer** - read `references/scripts.md`. Put it in a script
  with an interface an agent can use without reading the source,
  and keep dependency checks in the failure path.
- **Stating what the skill assumes, who decides,
  and when it is done** - read `references/contracts.md`.
- **Guidance or facts
  that more than one skill needs** - read `references/shared-material.md`.
  Design the skill against its neighbours,
  and give each piece of guidance one home.
- **A skill depends on something that differs
  between the people or places
  that use it** - a forge,
  an issue tracker,
  an observability tool,
  where repositories sit on disk,
  how a particular app is run.
  Read `references/interfaces.md`.
  It describes writing the skill against an interface
  and resolving the implementation at run time,
  and keeps a catalog of resolution patterns.
- **Deciding where a skill lives,
  or making it user-invoked only
  or setting any other harness-level behavior** -
  read `references/harnesses.md`.
  Set it for every harness,
  or they behave differently.

For a new skill, `triggers.md`, `durability.md`, and `evidence.md` come first:
they decide whether the skill should exist,
what shape it takes,
and what it should say.
Before building it,
tell the user what the evidence says about its kind,
and wait for their answer when it says the kind does not pay off.

## Adding a topic

Add a reference under `references/`
and a line above that says when to read it.
Keep each reference about one design question,
and add worked examples from real skills where they exist.
