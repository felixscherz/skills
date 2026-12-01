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
They see your work only through the memory
and through the branches and pull requests you push.
Whatever another workspace needs to know
goes into one of those.

## Layout

The workspace has three layers.

Environment: the harnesses and tools.

- `flake.nix`, `flake.lock`: the harnesses and tools every workspace runs,
  pinned to the same versions.
- `bin/`: launchers that start a harness in this workspace.

Repositories: the code and the memory, and your work on them.

- `workspace.toml`: the project's repository inventory and memory remote,
  when configured. Clone repositories when a task needs them.
- `repositories/<repo>/`: clones of the project's repositories.
  They are the base for task worktrees.
  Never change, switch branches, or commit in them.
- `.worktrees/<task>/<repo>/`: task worktrees.
  All code changes happen here.
- `memory/`: the project's agent memory.

Agent context: what you are told and what you may reach.

- `AGENTS.md`: this file.
- `.claude/`, `.opencode/` or `opencode.jsonc`: harness configuration,
  with project skills where the selected harness can find them.
- `.envrc.local`: this workspace's owner, git identity, and credentials.
- `.home/`: the home folder the harnesses run in.

`.envrc.local`, `.home/`, `memory/`, `repositories/`, and `.worktrees/`
belong to this workspace and are git-ignored.
Everything else is the blueprint,
shared by every workspace of the project:
change it only when asked,
and keep it true for all of them.

## Work on a task

Give the task a short kebab-case name, such as `fix-login`,
and create one worktree for each repository it touches,
on the branch `$WORKSPACE_OWNER/<task>`
from the remote's default branch.
The owner in the branch name keeps branches from different workspaces apart.
Run from the workspace root:

```sh
repo=<repo>; task=<task>
[ -d "repositories/$repo" ] || git clone "<url from workspace.toml>" "repositories/$repo"
git -C "repositories/$repo" fetch origin
git -C "repositories/$repo" worktree add -b "$WORKSPACE_OWNER/$task" \
  "$PWD/.worktrees/$task/$repo" \
  "$(git -C "repositories/$repo" symbolic-ref --short refs/remotes/origin/HEAD)"
```

When the branch or the folder already exists,
it belongs to a task already in progress:
continue it if it is yours,
otherwise pick another name.
This layout is the convention for worktrees in this workspace;
it replaces any other worktree location you know of.

Leave a task's worktrees in place until the user asks to remove them,
then `git -C repositories/<repo> worktree remove "$PWD/.worktrees/<task>/<repo>"`
from the workspace root,
which refuses when there are uncommitted changes.
Report those instead of forcing.

## Memory

The project's agent memory is the git repository at `memory/`.
Workspaces share it through its Git remote when configured.
Before you start,
read `memory/README.md` and follow it.
It says how to read the memory,
what is worth writing,
and how to share what you write with the other workspaces.

## Tools

Use the launcher in `bin/` to run the harness and the agent tools pinned
by `flake.nix` and `flake.lock`. The launcher gives the harness its own
home in `.home/` so it uses this workspace's configuration and login.
For builds and tests, follow each repository's instructions and use its
toolchain. If an agent tool is missing, tell the user which one belongs in
the workspace toolset.

## Credentials

`.envrc.local` holds this workspace's credentials.
Never print it, copy it into another file, or commit it.
When a command fails for missing credentials,
tell the user which variable to set.
