# {{project}} workspace

This folder is a workspace for {{project}}:
an initialized checkout of the project's blueprint.
Its owner is `$WORKSPACE_OWNER`,
a person or an agent.
Other workspaces of {{project}} exist,
owned by other people and agents,
each a clone of the same blueprint,
this folder's own git repository.
You never see their files.
They see your work only through what you push
to the repositories' remotes,
such as branches and pull requests.
Whatever another workspace needs to know
goes there.

## Who works here

- **The Chief of Staff** runs in `cos/`
  and reads `cos/AGENTS.md` as well as this file.
  It talks with the owner,
  keeps the long-term memory,
  and hands tasks to workers.
  It does no feature work itself.
- **A worker** is an agent the Chief of Staff starts for one task.
  It works only in the task's worktrees,
  which its brief names.

## Layout

The workspace has three layers.

Environment: what a shell in the workspace gets.

- `.envrc`: loads `.envrc.local` when direnv is on.

Repositories: the project's repositories, and the work on them.

- `workspace.toml`: the project's repository inventory.
  Clone repositories when a task needs them.
- `repositories/<repo>/`: clean clones of the project's repositories,
  on their default branch.
  They are read-only references and the base for task worktrees.
  Never change, switch branches, or commit in them.
- `worktrees/<task>/<repo>/`: task worktrees,
  created for a task and removed when it is done.
  All code changes happen here.
  Read a repository's own `AGENTS.md` or `CLAUDE.md` before changing it.
- `bin/create-worktree`, `bin/cleanup-worktree`: create and remove them.

Agent context: what you are told and what you may reach.

- `AGENTS.md`: this file.
- `cos/AGENTS.md`: the Chief of Staff's instructions.
- `cos/memory/`: the Chief of Staff's memory.
- `.agents/skills/`: the project's skills.
- Each supported harness's project configuration,
  such as `.mcp.json`: the project's MCP servers and settings.
- `.envrc.local`: this workspace's owner, git identity, and credentials.

`.envrc.local`, `repositories/`, `worktrees/`, and `cos/memory/`
belong to this workspace and are git-ignored.
Everything else is the blueprint,
shared by every workspace of the project:
change it only when asked,
and keep it true for all of them.

## Task worktrees

A task has a short kebab-case name, such as `fix-login`,
and one worktree for each repository it touches,
on the branch `$WORKSPACE_OWNER/<task>`
from the remote's default branch.
The owner in the branch name keeps branches from different workspaces apart.

```sh
bin/create-worktree <task> <repo>...   # prints each worktree's path
bin/cleanup-worktree <task> [<repo>...]
```

`create-worktree` clones a missing repository from `workspace.toml`,
and refuses when the task's branch or folder already exists:
that task is in progress;
continue it if it is yours,
otherwise pick another name.
`cleanup-worktree` keeps a worktree
that has uncommitted changes
or commits on no remote branch,
and says so.
Report those instead of forcing.
This layout is the convention for worktrees in this workspace;
it replaces any other worktree location you know of.

## Tools

Tools come from the machine.
For builds and tests, follow each repository's instructions and use its
toolchain. If a tool is missing, tell the user which one to install.

## Credentials

`.envrc.local` holds this workspace's credentials.
Never print it, copy it into another file, or commit it.
When a command fails for missing credentials,
tell the user which variable to set.
