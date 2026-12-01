---
name: agent-workspace
description: Use when the user wants to create, join, or change an agent workspace - one folder per owner (a person or an agent) that holds a project's repositories, a shared agent memory, harness configuration, launchers, and its tools pinned in a Nix flake, versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone the repositories a workspace is missing, set up its memory, add a repository, or change its AGENTS.md, launchers, or harness configuration. Not needed for ordinary work inside a workspace, whose AGENTS.md and memory/README.md explain everything; not for a software factory (software-factory).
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
  Named by `WORKSPACE_OWNER` in its `.envrc.local`.

The other terms belong to one of the three layers below.

- Environment:
  - **Toolset**: the harnesses and tools every workspace runs,
    declared in `flake.nix`
    and pinned to exact versions in `flake.lock`.
    Claude Code and opencode come from
    [llm-agents.nix](https://github.com/numtide/llm-agents.nix),
    which packages them as they are released.
  - **Launcher**: a script in `bin/`
    that starts a harness at the workspace root,
    with `.envrc.local` loaded,
    the toolset on `PATH`,
    and the harness home as `HOME`.
- Repositories:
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
- Agent context:
  - **Harness home**: `.home/`,
    the home folder a launcher gives the harness.
    The harness reads its global configuration, skills, and logins there,
    so nothing from the owner's own home folder reaches it.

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
| **Environment** | the harnesses and tools, and how a harness starts inside them | `flake.nix`, `flake.lock`, `.envrc`, `bin/` | none | rarely, for the whole project |
| **Repositories** | which repositories and memory are present, at which commits, and the task worktrees on them | `workspace.toml` | `memory/`, `repositories/`, `.worktrees/` | per task, in seconds, disposable |
| **Agent context** | what agents are told and what they may reach: instructions, harness configuration, skills, MCP servers, identity, credentials | `AGENTS.md`, `CLAUDE.md`, `.claude/`, `opencode.jsonc`, `.envrc.local.template` | `.envrc.local`, `.home/` | as the project's way of working changes |

The launchers belong to the environment,
but they also hold the agent context's boundary:
by pointing `HOME` into `.home/`,
they keep the owner's own configuration away from the harness.

## Layout

```
acme/                        a workspace
  .gitignore                 blueprint

  # Environment
  flake.nix, flake.lock      blueprint: the toolset
  .envrc                     blueprint: direnv loads the toolset and .envrc.local
  bin/claude, bin/opencode   blueprint: launchers

  # Repositories
  workspace.toml             blueprint: project name, memory, repositories
  memory/                    own clone of the memory
  repositories/<repo>/       own clones of the repositories
  .worktrees/<task>/<repo>/  own task worktrees

  # Agent context
  AGENTS.md                  blueprint: how to work here
  CLAUDE.md                  blueprint: `@AGENTS.md`
  .claude/, opencode.jsonc   blueprint: harness configuration and skills, when needed
  .envrc.local.template      blueprint: the variables a workspace needs
  .envrc.local               own: owner, git identity, credentials
  .home/                     own: the harness home, with the harnesses' logins
```

What is shared is in the blueprint;
what belongs to one owner is git-ignored.
The paths `memory/`, `repositories/`, `.worktrees/`, and `.home/` are fixed.

A workspace can be rebuilt from its blueprint alone,
on macOS or Linux:
the same blueprint commit
gives the same environment and the same agent context.
The owner's machine adds only Nix, direnv,
and what `.envrc.local` and `.home/` hold.
Two things stay outside the blueprint:
the commits checked out in the repositories layer,
which `workspace.toml` does not pin,
and the models, which the harness configuration names
but cannot pin.
To recreate one workspace exactly,
take its blueprint commit
and the commit of every clone and worktree in it.

The workspace explains itself.
Its `AGENTS.md` tells agents how to work in it,
and `memory/README.md` tells them how to use the memory.
Keep those files complete:
an agent working in the workspace
does not have this skill.

## Rules

- **Ask before writing outside the workspace folder**,
  and before pushing the blueprint or the memory.
- **Never read, print, or commit `.envrc.local` or `.home/`.**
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
   and copy `templates/workspace/` into it,
   dotfiles included,
   keeping the launchers in `bin/` executable:
   `cp -R templates/workspace/. <path>`.
   Each file lands where the workspace needs it.
   Replace every `{{...}}`.
   Drop the launcher in `bin/` of each harness the project does not use,
   and its package in `flake.nix`.
   Drop the memory section of `AGENTS.md`
   when the project has no memory.
   Add the tools agents need on every task,
   such as a cloud CLI,
   to `flake.nix`.
   A repository's build toolchain is not one of them:
   it stays in that repository.
3. `git add -A`, then `nix flake lock`:
   Nix sees only the files git tracks.
   Commit the blueprint with `flake.lock`.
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
   The machine needs Nix with flakes enabled,
   and direnv when the owner wants the toolset in their shell.
   When `nix` is missing,
   tell the user to install it,
   for example with the Determinate Systems installer,
   instead of installing it yourself.
   When Nix reports `experimental Nix feature 'nix-command' is disabled`,
   tell the user to add `experimental-features = nix-command flakes`
   to `~/.config/nix/nix.conf`.
   To fetch the harnesses prebuilt instead of building them,
   the user adds llm-agents.nix's binary cache
   to `/etc/nix/nix.conf`, which needs root:
   `extra-substituters = https://cache.numtide.com` and
   `extra-trusted-public-keys = niks3.numtide.com-1:DTx8wZduET09hRmMtKdQDxNNthLQETkc/yaX7M4qK0g=`.
2. `cp .envrc.local.template .envrc.local`,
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
   or `claude` in the workspace after `direnv allow`.
   The first start builds the toolset, which takes a while.
   Each workspace logs in to its harnesses once,
   because the harness home holds no login:
   `/login` in `bin/claude`, `bin/opencode auth login`,
   or a token in `.envrc.local`.
   Always through the launcher:
   a harness started any other way logs in to the owner's home, not the workspace's.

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
   `templates/memory/README.md` as `README.md`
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

Takes effect on the next launcher start,
or when direnv reloads,
which builds the new toolset first.

- **Add a tool**:
  add its package to `flake.nix`,
  run `nix flake lock`,
  and commit both files.
  Only tools agents need on every task belong here;
  a repository's build toolchain stays in that repository.
- **Update the harnesses and tools**:
  `nix flake update`,
  check that `bin/claude --version` and `bin/opencode --version` start,
  and commit `flake.lock`.
  Pin a single input with `nix flake update <input>`.
- **Launcher behavior**,
  such as default flags:
  in `bin/<harness>`,
  on the line that starts the harness.
  Keep `HOME` and the `XDG_*` variables pointing into `.home/`,
  and, for Claude Code, the `claudeMdExcludes` setting:
  without them, the owner's own configuration
  and instruction files in the folders above the workspace
  reach the harness.
- **opencode's server port**:
  opencode runs one background server per home,
  and every TUI started through `bin/opencode` shares it.
  Every home defaults to the same port,
  so `bin/opencode` gives each workspace its own on the first start,
  derived from the workspace's path,
  and keeps it in `.home/`.
  When two workspaces land on one port,
  the second server fails to start, naming the port;
  give that workspace another with `bin/opencode service set port <port>`.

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
- **Add or move the memory**:
  set `[memory]` in `workspace.toml`
  and commit it
  (see Set up the memory).
- **Clone what is missing**: see Sync.
- **Task worktrees** need no change here:
  the workspace's `AGENTS.md` tells agents how to create and remove them.

### Agent context

Takes effect on the next harness start.

- **Change how agents work here**:
  edit `AGENTS.md`.
  It is read by every agent in every workspace of the project,
  so keep it short and true for all of them.
- **Harness configuration**,
  such as permissions or the model:
  in the harness's own place,
  `.claude/settings.json` for Claude Code,
  `opencode.jsonc` for opencode.
  Both are read only when the harness starts at the workspace root,
  which the launchers do.
  The owner's global configuration does not apply,
  so put everything the project needs here.
- **MCP servers**:
  in `.mcp.json` for Claude Code
  and under `mcp` in `opencode.jsonc`.
  A server's credentials go in `.envrc.local`, referenced by variable.
- **Skills**:
  in `.claude/skills/<name>/`,
  which both Claude Code and opencode read.
  The owner's global skills do not reach the harness,
  so copy in every skill the project's agents need.
- **Identity and credentials**
  are each workspace's own, in `.envrc.local`.
  For a variable every workspace needs,
  add it to `.envrc.local.template`,
  commit that,
  and tell the user which workspaces must fill it in.
  Logins live in `.home/`;
  the owner renews them through the launcher.
