---
name: setup-memory
description: User-invoked setup of an agent memory, so agents can look up earlier sessions - keeping every harness's session logs long enough, and telling agents which sessions belong to a project. Use when the user asks to set up, check, or change agent memory for a project or this machine, or to keep sessions longer. Not for looking something up in past sessions (recall).
disable-model-invocation: true
metadata:
  depends-on: recall
  opencode/autoinvoke: false
---

# Set up memory

An agent's memory is the sessions its harnesses keep:
the `recall` skill looks things up in them.
Setting it up means making sure
the sessions are kept,
and that agents know which of them belong to a project.
Nothing here creates notes or copies sessions.

The session logs hold everything that passed through a session,
secrets included.
They stay on this machine:
never copy them into a repository
or anywhere that is pushed or shared.

## 1. Find the session stores

For each harness on this machine,
find where it keeps its sessions
in the environment of this session,
with the commands in [../recall/references/sessions.md](../recall/references/sessions.md).
A harness run with a changed environment,
such as a project's own data directory,
keeps its sessions there,
and `recall` finds them from that environment;
set up that store, not the global one.

## 2. Keep the sessions

For each harness,
find out how long it keeps sessions
and what setting changes that,
from its settings and its current docs.
Claude Code,
for one,
deletes sessions older than `cleanupPeriodDays`
in the `settings.json` of its config folder
(`$CLAUDE_CONFIG_DIR`, or `~/.claude`),
30 days by default.

Show the user what each harness keeps now,
how far back the oldest session on disk goes,
and the setting you propose.
Change it only after they agree,
and keep the rest of the settings file as it is.

## 3. Say which sessions belong to the project

Skip this for a project in a single repository
whose worktrees all sit below it:
`recall` finds its sessions on its own.

Otherwise,
such as a workspace of several repositories,
or worktrees outside the repository,
agree with the user on the folders whose sessions belong to the project,
and add a line to the `AGENTS.md` that every session in them loads,
usually the one in the folder above them:

```md
Past agent sessions are this project's memory:
the sessions, in every harness, whose working directory is under
<absolute path>[, or <absolute path>].
Use the `recall` skill to look something up in them.
```

Write absolute paths.
Show the line to the user before you write it.

## 4. Report

Tell the user in a few lines
which settings changed,
which file got the line,
and how far back the sessions now go.
