---
name: agent-workspace
description: Use when the user wants to create, join, or change an agent workspace - one folder per owner (a person or an agent) that holds a project's repositories, pi harness configuration, and launcher, versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone the repositories a workspace is missing, add a repository, or change its AGENTS.md, launcher, skills, or pi configuration. Not needed for ordinary work inside a workspace, whose AGENTS.md explains everything; not for a software factory (software-factory).
---

# Agent workspace

An agent workspace is an initialized checkout of a project blueprint.
The blueprint pins the harness, [pi](https://pi.dev), and its tools,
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
  - **pi**: the harness, installed on each machine,
    not by the workspace.
    Every workspace on a machine runs that machine's pi version,
    and tools such as `git` and `gh` come from the machine too.
    Each repository owns its build toolchain and dependencies.
  - **Launcher**: `bin/pi`,
    which starts the installed pi at the workspace root,
    with `.envrc.local` loaded
    and only the workspace's agent context.
- Repositories:
  - **Repository**: a git repository of the project's code,
    listed in `workspace.toml`
    and cloned into `repositories/`.
  - **Task worktree**: a git worktree of one repository for one task,
    at `.worktrees/<task>/<repository>/`,
    on the branch `<owner>/<task>`.
- Agent context:
  - **Agent directory**: `.pi-agent/`,
    pi's user-level directory for this workspace,
    in place of the owner's `~/.pi/agent`.
    It holds the workspace's logins, sessions, and user-level settings.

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
| **Environment** | how pi starts | `.envrc`, `bin/pi` | none | rarely, for the whole project |
| **Repositories** | the repository inventory and per-task checkouts | `workspace.toml` | `repositories/`, `.worktrees/` | per task; checkouts are disposable |
| **Agent context** | what agents are told and what they may reach: instructions, harness configuration, skills, MCP servers, identity, credentials | `AGENTS.md`, `.pi/`, `.agents/skills/`, `.envrc.local.template` | `.envrc.local`, `.pi-agent/` | as the project's way of working changes |

The launcher belongs to the environment,
but it also holds the agent context's boundary.
pi loads the owner's own configuration from three places,
and `bin/pi` closes each with a documented flag:

| Owner's configuration | Closed by |
| --- | --- |
| `~/.pi/agent`: logins, settings, extensions, MCP servers, global `AGENTS.md` | `--agent-dir .pi-agent` |
| `~/.agents/skills` | `--no-skills --skill .agents/skills` |
| `AGENTS.md` and `CLAUDE.md` in every folder above the workspace | `--no-context-files --append-system-prompt AGENTS.md` |

On the first start, `bin/pi` trusts the workspace in `.pi-agent/trust.json`,
so pi and its subcommands load the blueprint's `.pi/`
without asking.
`--approve` would trust only one session,
and subcommands such as `pi mcp` reject it.
This was checked with pi 1.7.0.
The boundary covers configuration and logins;
it is not a filesystem or network sandbox.
Because context files are off,
pi does not load a repository's own `AGENTS.md`;
the workspace's `AGENTS.md` tells agents to read it.

## Layout

```
acme/                        a workspace
  .gitignore                 blueprint

  # Environment
  .envrc                     blueprint: direnv loads .envrc.local and puts bin/ on PATH
  bin/pi                     blueprint: the launcher

  # Repositories
  workspace.toml             blueprint: project name, repositories
  repositories/<repo>/       own clones of the repositories
  .worktrees/<task>/<repo>/  own task worktrees

  # Agent context
  AGENTS.md                  blueprint: how to work here
  .pi/                       blueprint: settings, MCP servers, extensions, prompts, when needed
  .agents/skills/            blueprint: the project's skills, when needed
  .envrc.local.template      blueprint: the variables a workspace needs
  .envrc.local               own: owner, git identity, credentials
  .pi-agent/                 own: pi's agent directory, with logins and sessions
```

What is shared is in the blueprint;
what belongs to one owner is git-ignored.
The paths `repositories/`, `.worktrees/`, and `.pi-agent/` are fixed.
Skills, plugins, and MCP configuration can rely on these paths across
workspaces. A repository map in the blueprint can explain what each repo
does, so agents can choose what to clone from the inventory.

The blueprint commit gives you the tracked agent context.
To recreate a task's checked-out inputs,
record the blueprint commit, the pi version, and the commit of each repository.
`workspace.toml` lists repositories without pinning their refs.
The pi version, tools on the machine, credentials,
model behavior, and live services are external inputs.

The workspace explains itself.
Its `AGENTS.md` tells agents how to work in it.
Keep it complete:
an agent working in the workspace
does not have this skill.

## Rules

- **Ask before writing outside the workspace folder**,
  and before pushing the blueprint.
- **Never read, print, or commit `.envrc.local` or `.pi-agent/`.**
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
2. Create the folder, `git init` it,
   and copy `templates/workspace/` into it,
   dotfiles included,
   keeping `bin/pi` executable:
   `cp -R templates/workspace/. <path>`.
   Each file lands where the workspace needs it.
   Replace every `{{...}}`.
3. Commit the blueprint.
4. Join it as its first owner:
   continue at step 2 of Join a workspace.
5. Tell the user to add a remote for the blueprint and push it,
   so others can join.

## Join a workspace

For a teammate, an agent,
or a second workspace of my own.

1. `git clone <blueprint-url> <path>`.
   The machine needs pi,
   and direnv when the owner wants `pi` and `.envrc.local` in their shell.
   When `pi` is missing,
   tell the user to install it with `curl -fsSL https://pi.dev/install.sh | sh`
   instead of installing it yourself.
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
   `bin/pi` from anywhere,
   or `pi` in the workspace after `direnv allow`, which puts `bin/` on `PATH`.
   Each workspace logs in once,
   because its agent directory holds no login:
   `/login` in `bin/pi`, `bin/pi auth login <provider>`,
   or a provider's API key in `.envrc.local`.
   Always through the launcher:
   pi started any other way uses the owner's `~/.pi/agent`, skills, and instruction files.

Never point two workspaces at one clone
of a repository.
Each workspace has its own;
they meet at the remotes.

### Run a disposable workspace

- Start from a known blueprint commit.
  Install a fixed pi version on the runner,
  such as `npm install -g --ignore-scripts @earendil-works/pi-coding-agent@<version>`,
  so runs are comparable.
  Use the launcher so the job does not need direnv or a developer's login.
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
or when direnv reloads.

- **Update pi**:
  each owner runs `pi update` on their machine;
  it updates every workspace there.
  The blueprint does not record a version.
- **Launcher behavior**,
  such as default flags:
  in `bin/pi`,
  on the line that starts a session.
  Keep the flags that hold the boundary
  (`--agent-dir`, `--no-skills`, `--skill`, `--no-context-files`, `--append-system-prompt`):
  without them, the owner's own configuration reaches pi.
  Keep the trust it saves:
  without it, pi asks on the first start and `bin/pi mcp` ignores `.pi/mcp.json`.
  pi's subcommands (`auth`, `mcp`, `install`, `update`, and the like)
  reject session flags,
  so `bin/pi` passes them only `--agent-dir`.
  `bin/pi` takes `bin/` off `PATH` before it runs `pi`,
  so it does not start itself when direnv put `bin/` on `PATH`.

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
- **pi configuration**,
  such as the default model, tools, or packages:
  in `.pi/settings.json`.
  Extensions go in `.pi/extensions/`, prompt templates in `.pi/prompts/`.
  Install a pi package for the project with `bin/pi install -l <source>`;
  without `-l` it lands in `.pi-agent/` and stays in one workspace.
  Start through the launcher at the workspace root so the project
  configuration applies before working in a task worktree.
  The owner's `~/.pi/agent` does not apply,
  and `.pi-agent/settings.json` belongs to one workspace,
  so put everything the project needs in `.pi/`.
- **MCP servers**:
  in `.pi/mcp.json`, under `mcpServers`.
  Refer to credentials by environment variable, such as `${GITHUB_TOKEN}`;
  OAuth sign-ins (`bin/pi mcp login <server>`) stay in `.pi-agent/`. Pin local server packages
  too if the config fetches them at runtime. Pinning a package runner like
  `uvx` does not pin the packages it fetches.
- **Skills**:
  in `.agents/skills/<name>/`,
  the only skills `bin/pi` loads.
  The owner's global skills do not reach pi,
  so track the skills the project's agents need,
  and keep any links inside the blueprint.
- **Identity and credentials**
  are each workspace's own, in `.envrc.local`.
  For a variable every workspace needs,
  add it to `.envrc.local.template`,
  commit that,
  and tell the user which workspaces must fill it in.
  Logins live in `.pi-agent/`;
  the owner renews them through the launcher.
