# Durability: what stays useful as models get better

Models keep getting better at software engineering,
and much of what a skill says today
they will soon know on their own.
Guidance a model already follows
costs context,
competes with the rules that still matter,
and turns into noise.
Write a skill so that it keeps paying off
when the model reading it is far better than today's.

## The test

For each piece of a skill, ask:
would a much better engineer
joining my team
still need to be told this?

- **Yes, because it is about me.**
  What I want to see,
  where the agent stops and waits for me,
  who decides what,
  and the shape of what I read at the end.
  No amount of skill tells a model these,
  because they are facts about the person,
  not about the craft.
  This is what a skill is for.
- **No, because it is how to do the work well.**
  Type design, testing practice,
  domain modelling, review heuristics,
  how to debug.
  A better model knows these already,
  and knows them better than a page can say.
  Leave them out.
- **Yes, but because of this codebase.**
  The PR template,
  where specs go,
  when a change counts as done,
  how branches are named.
  These change from team to team,
  so they belong in the repository:
  its `AGENTS.md`, its docs,
  and its checks.
  A global skill that states them
  imposes one team's habits on every other.

## What passes the test

What survives usually takes one of three forms:

- **A gate.**
  A point where the agent stops and waits:
  a diagnosis before any fix,
  a design the user accepts before it is built,
  nothing posted or pushed without a go-ahead.
- **An output shape.**
  The form of what I read and act on:
  a diagnosis with its evidence,
  a review with numbered findings,
  the decisions an agent made in my place.
- **A named workflow.**
  A procedure I start by name,
  because I want it done my way,
  such as deepening a module or cleaning up worktrees.
  The name is part of my vocabulary;
  the procedure is how I want it done,
  not how a model would do it unprompted.

## What follows for the shape of a skill

- Prefer small skills,
  each with its own trigger,
  over one large skill that routes.
  A router,
  tracing rules,
  and "read the reference in full" rules
  mostly exist to manage size,
  and go away with it.
- Write the steps that carry a gate or a preference.
  Leave out the steps a competent engineer would take anyway.
- When a skill mostly explains the craft,
  ask whether it should exist at all.

`engineering` was split along this line:
one large package of playbooks and principles
became `bug`, `review`, `design`, `delegate`,
`deepen`, `find-friction`, and `cleanup-worktrees`,
which hold only what I want from agents,
and the principles went away.
