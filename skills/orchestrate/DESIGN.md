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

The patterns come from two sources:

- the article
  [5 agent orchestration patterns backed by research](https://x.com/googlecloud/status/2123428849262248255)
  by YK Sugi, Google Cloud,
  with the first five patterns and the studies behind them;
- the video
  [7 agent orchestration patterns backed by research](https://www.youtube.com/watch?v=IA6tr2Vq-3s),
  which counts seven;
  passing instructions verbatim and the super team
  are the two this skill has beyond the article.

The article calls the patterns building blocks to mix and match,
not strict rules;
the super team is one such mix.

## The evidence behind each pattern's conditions

The article cites studies but does not name them,
so these are its claims as it states them.
They are why each pattern says when not to use it;
keep the conditions when changing a pattern.

- **Builder and verifier.**
  Models judge their own work poorly,
  struggle to fix their own reasoning without outside feedback,
  and favor their own output.
  Self-review stays fine for small changes
  or when tests give the feedback.
- **Parallel lanes.**
  In a 2026 study of 652 coding tasks,
  two agents on overlapping code succeeded about 30% less often
  than one agent doing both.
  In a Google and MIT study,
  teams scored up to 80.8% higher on a benchmark with independent parts,
  and 39% to 70% lower on one where each step depends on the last.
  Parallel subagents did not help with small bug fixes.
- **Best of N.**
  DeepMind's AlphaCode generated many candidates
  and filtered them by running them.
  In a 2024 study,
  pass rates kept climbing across thousands of attempts
  when an automatic check picked the winner,
  from 15.9% to 56% of real GitHub issues at 250 attempts for one model;
  picking by majority vote or a scoring model
  leveled off around 100 attempts.
- **Council of models.**
  Combining answers from several models
  scored higher than a single frontier model,
  and a panel of different models
  matched human judgment better than one large judge.
- **Specialist reviewers.**
  In a 1995 study,
  human review teams whose members each looked for a different kind of mistake
  found roughly 35% more mistakes
  than teams sharing one general checklist.
  For LLM judges,
  a team with different roles matched human judgment better than one judge,
  and did worse when all shared one role.

Every pattern has a cost,
so the skill starts with the choice,
and staying single-threaded is one of the options.
One rule holds across all patterns,
because it is about me rather than the craft:
the agent passes my words to subagents verbatim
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
- **Subagent reports are claims, not authority** (2026-12-08).
  Supervisors were talked into widening a subagent's scope
  28 to 85% of the time (arXiv:2610.27574),
  and instructions injected into one worker spread to others
  (AECP, arXiv:2610.06481).
  So a report that widens its scope is a proposal,
  and a requirement not in my request comes to me.
- **Parallel lanes share an interface file only the coordinator changes**
  (2026-12-08).
  Free messaging between workers did worse than a single agent;
  only interfaces the harness enforced came out ahead (AECP).
- **Every review loop has a limit** (2026-12-08).
  Loops that repeat until clean were where skills wasted the most
  (arXiv:2608.11888, measured on tests and checklists,
  applied here to review rounds by extrapolation).
  Three rounds, rerunning only the lenses with blockers,
  then what is left comes to me.
- **A reviewed-stack runs builder and verifier sequentially per PR**,
  because I often ask for each change to be reviewed
  before the next is stacked on it.
  It arranges the agents;
  it does not change who may approve or publish a change.
- **No announcement of the pattern before spawning** (2026-12-11).
  The skill asked the agent to say which pattern it chose
  before it spawned anything.
  The 2026-12-10 session review
  (`docs/evaluations/2026-12-10/`, finding 3)
  found it skipped in 2 of 6 runs and partial in 2 more,
  and I never redirected a pattern,
  so the rule never changed a decision and was removed.
- **A chief-of-staff session is not a pattern here** (2026-12-11).
  This skill arranges agents for one piece of work.
  A session in which the agent I talk to
  hands every errand to background workers
  to stay free for me
  is `chief-of-staff`,
  which uses this skill's briefing and claims sections
  and overrides only its default to stay single-threaded.
