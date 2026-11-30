# Setting up a project memory

Only when the user asks.
A project memory has two parts:
the memory itself, a git repository of notes,
and a line in the workspace's `AGENTS.md`
that tells agents where it is.

## 1. Decide with the user

- **The workspace.**
  The folder that holds every repository of the project,
  such as `~/workspaces/acme/`.
  Sessions find the memory
  through the `AGENTS.md` in this folder,
  so they have to run somewhere below it.
- **Where the memory lives.**
  By default `<workspace>/agent-memory/`.
  Keep it separate from the project's docs.
- **Whether it has a remote.**
  With one, agents push to `main`
  and every machine sees the same notes.
  Without one, it serves this machine only.

## 2. Create the memory

1. Create the folder and `git init` it,
   or clone the remote into it.
2. Fill `templates/README.md` into `<root>/README.md`
   with the user:
   what the project is,
   its repositories,
   and where the docs live.
3. Create the type folders from
   [notes.md](notes.md#layout).
4. Ask the user for the project's direction,
   and write it as the first `direction` note.
   Skip it if they have none yet,
   and leave the entry point's direction link empty.
5. Commit,
   and push if the repository has a remote.

## 3. Name it in the workspace's AGENTS.md

Add these lines to `<workspace>/AGENTS.md`,
creating the file if it is missing,
with the absolute path:

```md
This project has a project memory at <root>.
Load the `project-memory` skill at the start of work.
```

Show the user the lines before writing them.
Claude Code and opencode load this file
in every session below the workspace.
For another harness,
check that it loads `AGENTS.md` from parent folders,
and tell the user if it does not.

## 4. Check it

Start a session in one of the project's repositories
and ask it where the project memory is.
It must name the root without searching.
