# Design: chief-of-staff

## The idea

I want an agent that is always ready to talk with me.
The mental model is a chief of staff:
I ask for updates,
ask for something to get done,
and the chief of staff sends someone
to do the work or the research
instead of doing it in front of me.
So the agent I talk to stays free,
and the work happens in background workers.

It is a mode for one session,
started by name by the user or required by an agent's role instructions,
with as little structure as it needs.

## Earlier attempts, and what differs

This is the third try at the idea.

- **`chief-of-staff`, removed 2026-10-18 (`8f6b99c`).**
  Almost the same mode, but stricter:
  it took no first look at anything itself,
  talked to workers through files,
  and kept a memory and journal.
  It was folded into `agent-teams`.
- **`agent-workspace`'s `cos/AGENTS.md`, retired 2026-12-08 (`8e6fa70`).**
  A Chief of Staff tied to a workspace layout,
  with worktree scripts,
  starting in its own folder.
  Retired because nothing relied on it.

This version keeps only the mode:
no files, no memory, no workspace, no scripts.
It may look things up itself
(a few reads),
and keeps its list in the conversation.
The idea is that less imposed structure
makes it something I reach for.

## What it leaves out

- **A memory or a ledger file.**
  The list lives in the conversation for now (2026-12-11).
  What was done in earlier sessions
  is found with `recall`, as everywhere else.
- **How to arrange agents.**
  That is `orchestrate`.
  This skill says how the session with me runs;
  `orchestrate` says how agents are arranged
  for one piece of work.
  A worker's errand may itself run in parallel or in sequence.
  The one thing this skill overrides
  is `orchestrate`'s line on keeping small work in one thread:
  here work is handed off
  so the agent stays free,
  not so it goes faster.
- **The shape of a status update.**
  That is `catch-me-up`;
  this skill adds only the list it answers from.
- **How to spawn, wake, or close a worker in each harness.**
  Harness mechanics, as in `orchestrate`.
  The skill only says to check for finished workers every reply,
  because waking the main agent
  was confirmed in opencode
  and not in Codex (2026-12-11).
- **Agents that run without me.**
  I am present in this mode;
  when I hand something over and leave,
  `delegate` applies.
  Agents running on their own stay under "Later"
  in `docs/vision.md`.

## Decisions

- **Explicit mode only (2026-12-14).** Allow agent invocation across harnesses
  when the user names chief-of-staff mode or an agent's role instructions require it.
  Ordinary delegation and orchestration alone do not start the mode. This lets a
  persistent bot reference the skill without making every delegating agent a chief of staff.

The following are from the 2026-12-11 design session,
which ran three brainstorm agents
(failure modes, a real chief of staff, fit with this repo)
over a first draft.

- **Hand off after a few reads.**
  No edits and no commands with side effects in the main thread,
  so "a few reads" cannot stretch into doing the work.
- **Duplicate work stops for me.**
  When a new ask duplicates work in flight,
  the agent asks how it differs
  instead of starting a second worker.
- **A finished errand recalls why it was started**
  when it ran long enough for me to lose track.
- **Finished work does not interrupt.**
  It goes in a Meanwhile tail after the answer to my question;
  only a blocked worker or a failure breaks in.
- **Workers stop on questions only I can answer**,
  and the agent passes the question on verbatim
  and continues the same worker.
- **One worktree per worker that changes files**,
  carried over from `cos/AGENTS.md`.
- **The list is repeated when it changes**,
  so the latest copy survives a summary,
  and is rebuilt from the harness's workers when in doubt.
- **The review queue is watched.**
  Fanning out produces more than I can review
  ("Persistent Agents" in my notes);
  the agent says so instead of adding to a long queue.
- **The opencode `orchestrator` agent is ignored.**
  It is in my opencode config but unused.

## Checking it

Not yet tested against a real session (2026-12-11).
To check it,
read transcripts of a session with the mode on:
the main thread's tool calls per turn stay within a few reads,
it never sits on its own work while I wait,
status answers match the workers' real state,
and no worker's claim is passed on as checked.
Find sessions where I waited on a busy agent with `recall`
and use one as the case.

Retire it if `recall` shows I have not used it
for a month after it was installed.
