---
name: agent-workspace
description: Use when the user wants to create, join, or change an agent workspace - one folder per owner (a person or an agent) with a standard layout for a project's repositories, task worktrees, and agent context, run by a Chief of Staff agent that delegates tasks to workers in their own worktrees, versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone the repositories a workspace is missing, add a repository, or change its AGENTS.md, how its Chief of Staff works, skills, MCP servers, or harness configuration. Not needed for ordinary work inside a workspace, whose AGENTS.md explains everything.
---

# Agent workspace

An agent workspace is an initialized checkout of a project blueprint:
a standard layout for the project's repositories,
task worktrees,
and agent context,
shared by everyone who works on the project.
Because every workspace puts things in the same place,
skills and instructions written for the workspace
can rely on that layout
instead of discovering it.

A person can keep a workspace;
an agent or a CI job can create one for a single task
and discard it after publishing its work.
Each workspace has its own checkouts and credentials.
Workspaces never share files;
they meet at the remotes of the repositories.

Inside a workspace,
a Chief of Staff agent works with the owner
and hands each task to a worker
in its own task worktrees.

A workspace is a place to work, not a sandbox.
The owner's own harness, configuration, and logins
apply inside it as anywhere else.

## Terms

- **Workspace**: the folder.
  An initialized checkout of the blueprint with the owner's own state.
- **Blueprint**: the git repository that versions
  what every workspace of the project shares.
  It is the workspace folder's own git repository.
- **Owner**: who works in a workspace.
  Named by `WORKSPACE_OWNER` in its `.envrc.local`.
- **Harness**: the agent the owner runs,
  such as Claude Code, Codex, opencode, or pi,
  installed on the machine, not by the workspace.
  Each owner picks their own.
- **Repository**: a git repository of the project's code,
  listed in `workspace.toml`
  and cloned into `repositories/`.
- **Task worktree**: a git worktree of one repository for one task,
  at `worktrees/<task>/<repository>/`,
  on the branch `<owner>/<task>`.
  Created and removed with `bin/create-worktree` and `bin/cleanup-worktree`.
- **Chief of Staff**: the agent the owner talks with,
  started in `cos/`.
  It keeps the workspace's memory in `cos/memory/`
  and delegates each task to a worker.
  It does no feature work itself.
- **Worker**: a subagent the Chief of Staff starts for one task,
  working only in that task's worktrees.

## Three layers

A workspace is three layers.
They change at different speeds and for different reasons,
so each has its own files
and its own way of reaching the other workspaces.
Before changing a workspace,
decide which layer the change belongs to;
that tells you what to edit and how to apply it.

| Layer | Holds | Blueprint | Own, git-ignored | Changes |
| --- | --- | --- | --- | --- |
| **Environment** | the variables a shell in the workspace gets | `.envrc` | none | rarely, for the whole project |
| **Repositories** | the repository inventory and per-task checkouts | `workspace.toml`, `bin/` | `repositories/`, `worktrees/` | per task; checkouts are disposable |
| **Agent context** | what agents are told, remember, and may reach: instructions, memory, skills, MCP servers, identity, credentials | `AGENTS.md`, `cos/AGENTS.md`, `.agents/skills/`, each harness's project configuration, `.envrc.local.template` | `cos/memory/`, `.envrc.local` | as the project's way of working changes |

## Layout

```
acme/                        a workspace
  .gitignore                 blueprint

  # Environment
  .envrc                     blueprint: direnv loads .envrc.local

  # Repositories
  workspace.toml             blueprint: project name, repositories
  bin/create-worktree        blueprint: create a task's worktrees
  bin/cleanup-worktree       blueprint: remove a finished task's worktrees
  repositories/<repo>/       own clean clones, read-only references
  worktrees/<task>/<repo>/   own task worktrees

  # Agent context
  AGENTS.md                  blueprint: how to work here, for every agent
  cos/AGENTS.md              blueprint: the Chief of Staff's instructions
  cos/memory/                own: the Chief of Staff's agent memory
  .agents/skills/            blueprint: the project's skills, when needed
  .claude/skills             blueprint: a link to ../.agents/skills, for Claude Code
  .mcp.json, ...             blueprint: each harness's project configuration, when needed
  .envrc.local.template      blueprint: the variables a workspace needs
  .envrc.local               own: owner, git identity, credentials
```

What is shared is in the blueprint;
what belongs to one owner is git-ignored.
The paths `repositories/`, `worktrees/`, `bin/`, `cos/`, and `.agents/skills/` are fixed,
and every harness the team uses finds the same agent context,
so skills, MCP configuration, and instructions
can rely on them across workspaces.
A repository map in the blueprint can explain what each repository does,
so agents can choose what to clone from the inventory.

The blueprint commit gives you the tracked agent context.
To recreate a task's checked-out inputs,
record the blueprint commit, the harness and its version,
and the commit of each repository.
`workspace.toml` lists repositories without pinning their refs.

The workspace explains itself.
Its `AGENTS.md` tells agents how to work in it.
Keep it complete:
an agent working in the workspace
does not have this skill.

## Rules

- **Ask before writing outside the workspace folder**,
  and before pushing the blueprint.
- **Never read, print, or commit `.envrc.local`.**
  Tell the user which variables to fill in.
- **The owner is not in the blueprint.**
  Everything in a tracked file is the same for every workspace.
- **A blueprint change reaches other workspaces
  when they pull it.**
  Commit it in the workspace root
  and tell the user to push it.
- **Keep the harnesses in step.**
  An MCP server, skill, or setting the project needs
  goes into the configuration of every harness the blueprint supports,
  so an agent gets the same context whichever harness its owner runs.

## Create a workspace

For a project that has no blueprint yet.

1. Settle with the user,
   asking only what the request leaves open:
   - where the workspace goes,
     usually `~/workspaces/<project>`
   - the project's name
   - its repositories: name and clone URL
   - the harnesses the team uses
2. Create the folder, or use the one the user names,
   `git init` it,
   and copy `templates/workspace/` into it,
   dotfiles included:
   `cp -R templates/workspace/. <path>`.
   Each file lands where the workspace needs it.
   Replace every `{{...}}`.
   For Claude Code,
   link its skills folder to the shared one:
   `mkdir -p .claude && ln -s ../.agents/skills .claude/skills`.
3. When the folder already holds git repositories,
   move each into `repositories/`
   and add it to `workspace.toml`
   with its `origin` URL.
   Move only a clean checkout of its default branch;
   for one with uncommitted changes, other local branches, or unpushed commits,
   tell the user and leave it where it is.
4. Commit the blueprint.
5. Join it as its first owner:
   continue at step 2 of Join a workspace.
6. Tell the user to add a remote for the blueprint and push it,
   so others can join.

## Join a workspace

For a teammate, an agent,
or a second workspace of my own.

1. `git clone <blueprint-url> <path>`.
   The machine needs the owner's harness,
   and direnv so a shell in the workspace gets `.envrc.local`.
2. `cp .envrc.local.template .envrc.local`,
   and tell the user to fill it in:
   `WORKSPACE_OWNER`,
   the git identity,
   and the credentials.
   An agent's workspace gets its own git identity
   and a token scoped to what it may do,
   so its commits and pull requests show who made them.
3. Sync the repositories needed for the task (see Sync).
4. Set up an agent memory in `cos/memory/`
   for the Chief of Staff.
   It is this workspace's own and has no remote unless the owner adds one.
   `cos/AGENTS.md` already tells the Chief of Staff where it is.
   Skip this for a disposable workspace.
5. Tell the user to run `direnv allow` once,
   then start their harness in `cos/` to work with the Chief of Staff.
   A harness started outside a direnv shell
   does not get the workspace's identity and credentials.

Never point two workspaces at one clone
of a repository.
Each workspace has its own;
they meet at the remotes.

### Run a disposable workspace

- Start from a known blueprint commit,
  and a fixed version of the harness on the runner,
  so runs are comparable.
- Supply the owner, git identity, and scoped credentials noninteractively,
  and load them without direnv:
  `set -a; . ./.envrc.local; set +a`
  before starting the harness.
  The run's agent works as a worker on one task:
  it creates the task's worktrees with `bin/create-worktree`
  and needs no Chief of Staff or memory.
  Clone only the repositories the task needs.
  Use explicit refs when replaying a task, and record the revisions the run used.
- Keep each change in the repository it belongs to.
  In a one-off run, publish them with the required approval or export them
  as recoverable artifacts before disposing of the workspace.

## Sync

Clone the repositories from `workspace.toml`
that the task needs and that are missing.
Clone the full inventory when the user asks for it.
When neither a task nor the repositories are named,
ask which to clone.
Leave every existing clone as it is:
it may hold someone's work.

```sh
git clone <url> repositories/<name>   # for each selected [[repository]] that is missing
```

Name the folders in `repositories/`
that `workspace.toml` does not list,
and leave them.
Clone other repositories when a task needs them.

## Change a workspace

Find the layer the change belongs to,
then change it as that layer says.
A change to the blueprint reaches other workspaces
when they pull it;
commit it in the workspace root
and tell the user to push it.
A change to what a workspace owns
stays in that workspace.

### Environment

- **A variable every shell in the workspace needs**
  and that is the same for every workspace:
  in `.envrc`.
  Takes effect when direnv reloads.

### Repositories

Only `workspace.toml` is shared.
The clones and worktrees belong to their workspace:
never change another workspace's,
and never point two workspaces at one clone.

- **Add a repository**:
  add a `[[repository]]` to `workspace.toml`,
  clone it into `repositories/`,
  and commit `workspace.toml`.
  Other workspaces clone it with Sync after they pull.
- **Clone what is missing**: see Sync.
- **Task worktrees** need no change here:
  agents create and remove them with the scripts in `bin/`,
  which the workspace's `AGENTS.md` explains.
  Change those scripts in the blueprint only when every workspace should get the change.

### Agent context

Takes effect on the next harness start.

- **Change how agents work here**:
  edit `AGENTS.md`.
  It is read by every agent in every workspace of the project,
  so keep it short and true for all of them.
- **Change how the Chief of Staff works**,
  such as how it delegates or what it keeps in memory:
  edit `cos/AGENTS.md`.
  What one Chief of Staff remembers
  is in its own `cos/memory/`, not in the blueprint.
- **Skills**:
  in `.agents/skills/<name>/`,
  which Claude Code reads through the `.claude/skills` link.
- **MCP servers and harness settings**:
  in each supported harness's project configuration,
  such as `.mcp.json` for Claude Code.
  Check where the harness reads project configuration,
  and add the server or setting to every supported harness.
  Refer to credentials by environment variable, such as `${GITHUB_TOKEN}`.
  Pin local server packages
  if the configuration fetches them at runtime;
  pinning a package runner like `uvx`
  does not pin the packages it fetches.
- **Support another harness**:
  add its project configuration,
  carrying every MCP server and setting the others have,
  and name it in `AGENTS.md`.
- **Identity and credentials**
  are each workspace's own, in `.envrc.local`.
  For a variable every workspace needs,
  add it to `.envrc.local.template`,
  commit that,
  and tell the user which workspaces must fill it in.
