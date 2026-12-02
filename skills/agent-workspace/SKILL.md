---
name: agent-workspace
description: Use when the user wants to create, join, or change an agent workspace - one folder per owner (a person or an agent) that holds a project's repositories, harness configuration, launchers, and its tools pinned in a Nix flake, versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone the repositories a workspace is missing, add a repository, or change its AGENTS.md, launchers, or harness configuration. Not needed for ordinary work inside a workspace, whose AGENTS.md explains everything; not for a software factory (software-factory).
---

# Agent workspace

An agent workspace is an initialized checkout of a project blueprint.
The blueprint pins the harness and its tools,
lists the project's repositories,
and gives the agent context a predictable layout.
A person can keep a workspace;
an agent or a CI job can create one for a single task
and discard it after publishing its work.

Each workspace has its own checkouts and credentials.
Workspaces never share files;
they meet at the remotes of the repositories.

## Terms

- **Workspace**: the folder.
  An initialized checkout of the blueprint with the owner's own state.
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
    Pin tools that the harness, agents, skills, or local integrations need.
    Each repository owns its build toolchain and dependencies.
    Claude Code and opencode come from
    [llm-agents.nix](https://github.com/numtide/llm-agents.nix),
    which packages them as they are released.
  - **Launcher**: a script in `bin/`
    that starts a harness at the workspace root,
    with `.envrc.local` loaded
    and the toolset on `PATH`.
- Repositories:
  - **Repository**: a git repository of the project's code,
    listed in `workspace.toml`
    and cloned into `repositories/`.
  - **Task worktree**: a git worktree of one repository for one task,
    at `.worktrees/<task>/<repository>/`,
    on the branch `<owner>/<task>`.
- Agent context:
  - **Owner's setup**: what the harness finds outside the blueprint:
    the owner's home folder (global configuration, skills, logins),
    their environment,
    and instruction files in the folders above the workspace.
    It adds to the blueprint's agent context.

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
| **Repositories** | the repository inventory and per-task checkouts | `workspace.toml` | `repositories/`, `.worktrees/` | per task; checkouts are disposable |
| **Agent context** | what agents are told and what they may reach: instructions, harness configuration, skills, MCP servers, identity, credentials | `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.opencode/` or `opencode.jsonc`, `.envrc.local.template` | `.envrc.local` | as the project's way of working changes |

The agent context comes in two layers.
The blueprint is the baseline every workspace gets;
the owner's setup adds to it,
the way global git config sits under a repository's.
Launchers do not hide the owner's setup:
harnesses read configuration from the home folder
and from every folder above the workspace,
so hiding it cannot be made complete without a sandbox.
A server or CI runner has no owner's setup,
so an agent there starts from exactly the blueprint.

## Layout

```
acme/                        a workspace
  .gitignore                 blueprint

  # Environment
  flake.nix, flake.lock      blueprint: the toolset
  .envrc                     blueprint: direnv loads the toolset and .envrc.local
  bin/claude, bin/opencode   blueprint: launchers

  # Repositories
  workspace.toml             blueprint: project name, repositories
  repositories/<repo>/       own clones of the repositories
  .worktrees/<task>/<repo>/  own task worktrees

  # Agent context
  AGENTS.md                  blueprint: how to work here
  CLAUDE.md                  blueprint: `@AGENTS.md`
  .claude/, .opencode/      blueprint: harness configuration, when needed
  .envrc.local.template      blueprint: the variables a workspace needs
  .envrc.local               own: owner, git identity, credentials
```

What is shared is in the blueprint;
what belongs to one owner is git-ignored.
The paths `repositories/` and `.worktrees/` are fixed.
Skills, plugins, and MCP configuration can rely on these paths across
workspaces. A repository map in the blueprint can explain what each repo
does, so agents can choose what to clone from the inventory.

The blueprint commit gives you the pinned toolset for the target platform
and the tracked agent context. To recreate a task's checked-out inputs,
record the blueprint commit, platform, and the commit of each repository.
`workspace.toml` lists repositories without pinning their refs. Credentials,
model behavior, and live services are external inputs.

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
- **The blueprint must work on its own.**
  Put everything the project's agents need in it:
  skills, MCP servers, settings, instructions.
  Never rely on something from the owner's setup,
  which a teammate or a server does not have,
  and never rely on its absence either.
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
   Add tools that support the agent environment,
   such as a cloud CLI,
   to `flake.nix`.
   A repository's build toolchain is not one of them:
   it stays in that repository.
3. `git add -A`, then `nix flake lock`:
   Nix sees only the files git tracks.
   Commit the blueprint with `flake.lock`.
4. Join it as its first owner:
   continue at step 2 of Join a workspace.
5. Tell the user to add a remote for the blueprint and push it,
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
3. Sync the repositories needed for the task (see Sync).
4. Tell the user how to start:
   `bin/claude` or `bin/opencode` from anywhere,
   or the launcher on `PATH` in the workspace after `direnv allow`.
   The first start fetches or builds the toolset.
   The harnesses use the owner's own logins.
   An agent's workspace, or a machine without them,
   logs in with a token in `.envrc.local`.
   Always start through the launcher:
   a harness started any other way misses the pinned toolset.

Never point two workspaces at one clone
of a repository.
Each workspace has its own;
they meet at the remotes.

### Run a disposable workspace

- Start from a known blueprint commit. Give the runner Nix with flakes
  enabled and configure a trusted binary cache for its platform. Use the
  launcher so the job does not need direnv or a developer's harness login.
- Supply the owner, git identity, and scoped credentials noninteractively.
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

Takes effect on the next launcher start,
or when direnv reloads,
which builds the new toolset first.

- **Add a tool**:
  add its package to `flake.nix`,
  run `nix flake lock`,
  and commit both files.
  Add tools for the agent, skills, or local integrations.
  A repository's build toolchain stays in that repository.
- **Update the harnesses and tools**:
  `nix flake update`,
  check that `bin/claude --version` and `bin/opencode --version` start,
  and commit `flake.lock`.
  Pin a single input with `nix flake update <input>`.
- **Launcher behavior**,
  such as default flags:
  in `bin/<harness>`,
  on the line that starts the harness.
  Keep a launcher to what the environment needs:
  the toolset on `PATH`, `.envrc.local` loaded,
  and the workspace root as the working folder.
  Do not override `HOME` or the `XDG_*` variables.
- **opencode's server**:
  opencode normally attaches every client to one background server per home,
  whose binary and environment are fixed by whichever client started it first,
  such as the desktop app or another workspace.
  `bin/opencode` passes `--standalone`,
  so each start runs a private server with the workspace's toolset and `.envrc.local`
  that ends with the client.
  Keep it:
  the pinned environment must apply to every process that runs an agent's tools.
  The cost is that no second client can attach to a running session.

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
  `.opencode/opencode.jsonc` or root `opencode.jsonc` for opencode.
  Start through the launcher at the workspace root so the project
  configuration applies before working in a task worktree.
  The owner's global configuration adds to it,
  but a teammate or a server does not have it,
  so put everything the project needs here.
- **MCP servers**:
  in `.mcp.json` for Claude Code
  and under `mcp` in the opencode config.
  Refer to credentials by environment variable. Pin local server packages
  too if the config fetches them at runtime. Pinning a package runner like
  `uvx` does not pin the packages it fetches.
- **Skills**:
  in `.claude/skills/<name>/`,
  which both Claude Code and opencode read.
  The owner's global skills reach the harness too,
  but only on the owner's machine,
  so track the skills the project's agents need. Use one tracked copy when
  several harnesses can discover it, and keep any links inside the blueprint.
- **Identity and credentials**
  are each workspace's own, in `.envrc.local`.
  For a variable every workspace needs,
  add it to `.envrc.local.template`,
  commit that,
  and tell the user which workspaces must fill it in.
  Harness logins are the owner's own;
  an agent's workspace or a server gets a token in `.envrc.local`.
