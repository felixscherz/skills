---
name: recall
description: Use when earlier agent sessions might hold the answer - the user asks what was done, decided, tried, or left open ("what did we do yesterday", "did we try this before", "where did we leave off", "what were the open tickets this week"), refers to an earlier conversation, or before work where an earlier decision, dead end, or finding might apply. Not for the user's personal notes and preferences (second-brain), and not for the state of the current session.
---

# Recall

Past sessions are the memory.
Every harness keeps a verbatim log of each session on this machine,
and looking something up there
beats any summary written at the time:
a summary keeps what its writer thought would matter,
and the log keeps everything.
So nothing is written down at the end of a session;
the session itself is the record.

## Which sessions

- **The project's.**
  The instructions you were given may name the folders
  whose sessions belong to the project,
  such as a line in an `AGENTS.md`.
  Without one,
  take the sessions whose working directory is
  the repository's root or one of its worktrees
  (`git worktree list`),
  or a folder below them.
  When the user asks across projects,
  such as "what did I do yesterday",
  take every session in the time asked about.
- **From every harness on this machine**,
  not only the one you run in:
  the same project may have been worked on
  in Claude Code, Codex, and opencode.
  Where each keeps its sessions,
  and how to list, search, and read them,
  is in [references/sessions.md](references/sessions.md).
- **Top-level sessions first.**
  Read a subagent's session
  when its work is what the question is about.

Leave out the current session:
it is already in your context.

## Look it up

1. Narrow by time and place:
   list the sessions in scope
   with their dates and titles.
2. Search them for the names, ticket and PR numbers, file names,
   and error text the question turns on.
   Search what the user and the agents said
   before tool output,
   and try other words when nothing matches.
3. Read the conversation around each hit,
   not only the matching line:
   what was asked,
   what was decided,
   and how it ended.
   A later session may have reversed it.
4. Check what you found against the present:
   the code,
   `git log`,
   and the state of the PRs and issues involved.
   A session holds what was believed then;
   the history of the code holds what landed.

## Answer

- Give the answer,
  and for each claim the session it comes from:
  harness, date, and session ID,
  so the user can open it.
- Say what you could not find,
  and where you looked.
- Never repeat a secret a session holds,
  such as a token or the contents of a `.env` file,
  even when it is part of the hit.

## When sessions are missing

- **Older than the harness keeps them**:
  Claude Code, for one,
  deletes sessions after 30 days by default.
  Say so,
  and tell the user which setting keeps them longer,
  such as `cleanupPeriodDays` in Claude Code's `settings.json`.
  Do not change the harness's settings yourself.
- **Stored differently than the reference says**,
  after a harness update:
  inspect the store
  (its tables, a few records, the keys they use),
  adapt the commands,
  and tell the user the reference is out of date.
