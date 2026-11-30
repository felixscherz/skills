---
name: agent-workspace
description: Use when the user wants to create, join, or change an agent workspace - one folder per owner (a person or an agent) that holds a project's repositories, a shared agent memory, harness configuration, and launchers, versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone the repositories a workspace is missing, set up its memory, add a repository, or change its AGENTS.md, launchers, or harness configuration. Not needed for ordinary work inside a workspace, whose AGENTS.md and memory/README.md explain everything; not for a software factory (software-factory).
---

# Agent workspace

An agent workspace is one folder
that holds everything one owner needs
to work on one project.
The owner is a person or an agent.
Several workspaces of one project exist side by side:
mine, a teammate's, one owned by an agent.
They share their setup through a blueprint
and what they learn through a memory.

## Terms

- **Workspace**: the folder.
  A clone of the blueprint,
  filled with the owner's own clones and credentials.
- **Blueprint**: the git repository that versions
  what every workspace of the project shares.
  It is the workspace folder's own git repository.
- **Owner**: who works in a workspace.
  Named by `WORKSPACE_OWNER` in its `.envrc`.
- **Repository**: a git repository of the project's code,
  listed in `workspace.toml`
  and cloned into `repositories/`.
- **Memory**: the project's agent memory,
  a git repository of notes agents write for each other,
  named in `workspace.toml`
  and cloned into `memory/`.
- **Task worktree**: a git worktree of one repository for one task,
  at `.worktrees/<task>/<repository>/`,
  on the branch `<owner>/<task>`.
- **Launcher**: a script in `bin/`
  that starts a harness at the workspace root
  with `.envrc` loaded.

## Layout

```
acme/                        a workspace
  workspace.toml             blueprint: project name, memory, repositories
  AGENTS.md                  blueprint: how to work here
  CLAUDE.md                  blueprint: `@AGENTS.md`
  .envrc.template            blueprint: the variables a workspace needs
  .gitignore                 blueprint
  bin/claude, bin/opencode   blueprint: launchers
  .claude/, opencode.jsonc   blueprint: harness configuration, when needed
  .envrc                     own: owner, git identity, credentials
  memory/                    own clone of the memory
  repositories/<repo>/       own clones of the repositories
  .worktrees/<task>/<repo>/  own task worktrees
```

What is shared is in the blueprint;
what belongs to one owner is git-ignored.
The paths `memory/`, `repositories/`, and `.worktrees/` are fixed.

The workspace explains itself.
Its `AGENTS.md` tells agents how to work in it,
and `memory/README.md` tells them how to use the memory.
Keep those files complete:
an agent working in the workspace
does not have this skill.

## Rules

- **Ask before writing outside the workspace folder**,
  and before pushing the blueprint or the memory.
- **Never read, print, or commit `.envrc`.**
  Tell the user which variables to fill in.
- **The owner is not in the blueprint.**
  Everything in a tracked file is the same for every workspace.
- **A blueprint change reaches other workspaces
  when they pull it.**
  Commit it in the workspace root
  and tell the user to push it.

## Create a workspace

For a project that has no blueprint yet.

1. Settle with the user,
   asking only what the request leaves open:
   - where the workspace goes,
     usually `~/workspaces/<project>`
   - the project's name
   - its repositories: name and clone URL
   - whether there is a memory to clone,
     one to create,
     or none yet
   - the harnesses to launch: `claude`, `opencode`, or both
2. Create the folder, `git init` it,
   and fill in the templates from `templates/`:

   | Template | Becomes |
   | --- | --- |
   | `workspace.toml` | `workspace.toml` |
   | `AGENTS.md` | `AGENTS.md` |
   | `CLAUDE.md` | `CLAUDE.md` |
   | `envrc.template` | `.envrc.template` |
   | `gitignore` | `.gitignore` |
   | `launcher` | `bin/<harness>` for each harness, executable |

   Replace every `{{...}}`.
   Drop the memory section of `AGENTS.md`
   when the project has no memory.
3. Commit the blueprint.
4. Set up the memory when the user wants one
   (see Set up the memory).
5. Join it as its first owner:
   continue at step 2 of Join a workspace.
6. Tell the user to add a remote for the blueprint and push it,
   so others can join.

## Join a workspace

For a teammate, an agent,
or a second workspace of my own.

1. `git clone <blueprint-url> <path>`.
2. `cp .envrc.template .envrc`,
   and tell the user to fill it in:
   `WORKSPACE_OWNER`,
   the git identity,
   and the credentials.
   An agent's workspace gets its own git identity
   and a token scoped to what it may do,
   so its commits and pull requests show who made them.
3. Sync it (see Sync).
4. Tell the user how to start:
   `bin/claude` or `bin/opencode` from anywhere,
   or `claude` in the workspace with direnv.

Never point two workspaces at one clone,
of the memory or of a repository.
Each workspace has its own;
they meet at the remotes.

## Sync

Clone what `workspace.toml` lists
and the workspace does not have yet.
Leave every existing clone as it is:
it may hold someone's work.

```sh
git clone <memory url> memory                    # when [memory] is set and memory/ is missing
git clone <url> repositories/<name>              # for each [[repository]] missing from repositories/
```

Name the folders in `repositories/`
that `workspace.toml` does not list,
and leave them.
When the user asks for only some repositories,
clone only those;
the rest are cloned when a task needs them.

## Set up the memory

1. Create it in `memory/`:
   `git init`,
   `templates/memory-README.md` as `README.md`
   with its `{{...}}` filled in with the user,
   and the folders
   `direction/`, `areas/`, `decisions/`, `explorations/`, `questions/`,
   each with a `.gitkeep`.
2. Ask the user for the project's direction,
   and write it as the first `direction` note,
   following the README.
   Skip it when they have none yet.
3. Commit in `memory/`.
4. Tell the user to create a remote,
   push to it,
   and set its URL in `[memory]` of `workspace.toml`.
   Without a remote the memory serves this workspace only.
   Several workspaces on one machine
   can share a local bare repository as the remote
   (`git init --bare ~/memories/<project>.git`).

## Change the blueprint

- **Add a repository**:
  add a `[[repository]]` to `workspace.toml`,
  clone it into `repositories/`,
  and commit `workspace.toml`.
- **Change how agents work here**:
  edit `AGENTS.md`.
  It is read by every agent in every workspace of the project,
  so keep it short and true for all of them.
- **Harness configuration**,
  such as permissions:
  in the harness's own place,
  `.claude/settings.json` for Claude Code,
  `opencode.jsonc` for opencode.
  Both are read only when the harness starts at the workspace root,
  which the launchers do.
- **Launcher behavior**,
  such as default flags:
  in `bin/<harness>`,
  below the line that sources `.envrc`.

Commit each change in the workspace root.
