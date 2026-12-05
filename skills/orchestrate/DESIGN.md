# Design: orchestrate

## The idea

A repertoire of orchestration patterns,
each with the kind of task where it pays off.
The patterns are vocabulary I use by name
("run a council of models on this"),
so an agent I ask for one
does it the same way every time,
and an agent that decides to spread work across agents on its own
picks from the same list
instead of inventing a structure each time.

The patterns come from a Google Cloud article on X,
[status 2123428849262248255](https://x.com/googlecloud/status/2123428849262248255),
which cites further sources,
and from the video
[7 agent orchestration patterns backed by research](https://www.youtube.com/watch?v=IA6tr2Vq-3s).

Every pattern has a cost,
so the skill starts with the choice,
and staying single-threaded is one of the options.
Two rules hold across all patterns,
because they are about me rather than the craft:
the agent says which pattern it chose before spawning anything,
and it passes my words to subagents verbatim
instead of paraphrasing them.

## What it leaves out

- **How to do the work inside a pattern.**
  How a verifier tests,
  or what a security reviewer looks for,
  is craft
  (`../skill-design/references/durability.md`).
  The skill says how the agents are arranged,
  not how each one does its job.
- **Harness mechanics.**
  How to spawn a subagent,
  pick its model,
  or give it a worktree
  differs between Claude Code, Codex, and opencode,
  so the patterns name what they need,
  such as isolation or a different model,
  and leave the how to the harness.
- **Agents that run on their own.**
  Long-running or autonomous orchestration
  stays under "Later" in `docs/vision.md`.
  This skill covers subagents
  that a coordinating agent starts and waits for within one task.

## Decisions

- **Patterns are kept as a list in one skill,
  not a skill each.**
  They share one trigger:
  work is about to be spread across agents.
  The choice between them is the point,
  so they live side by side with the table that chooses.
- **A council of models falls back to different framings**
  when the harness offers only one model,
  so the pattern works in every harness.
- **The council brings me its result before anything is built on it**,
  since it settles a judgment call,
  and those are mine to accept
  (as in `design`).
