# Design: agent-workspace

## The idea

A workspace is a defined place to work:
a standard layout and toolset
that I share with my engineering team,
and a blueprint from which agents' workspaces are made.

The layout is the point.
When every workspace puts the project's repositories
in the same place on the filesystem,
and has the same MCP servers and agent context,
such as skills and an `AGENTS.md`, where they are expected,
then skills written at the workspace level
can assume that layout instead of discovering it.
Writing skills and other agent context
gets much easier when the layout is clear.

## Direction

Toward sandboxes for background agents:
a skill that helps build a sandbox
with the right files, repositories, skills, and setup
for an agent to work in on its own.
Isolation belongs to that sandbox,
not to the workspace.

## What it leaves out

- **Isolation.**
  Keeping my own configuration and logins out of a workspace
  is not its job;
  it is a defined space to work in.
  Isolation belongs to the sandbox above.
  Commits that close leaks from my setup,
  such as running a single harness with flags that shut out my configuration,
  were experiments, not part of the idea,
  and were taken out again.
- **The details of the memory.**
  The Chief of Staff keeps an agent memory in `cos/memory/`,
  but how a memory is organized, read, and written
  is the memory's business, not the workspace's.
  `cos/AGENTS.md` names the folder,
  which is all an agent memory needs to be found,
  and says nothing of its insides.
  So the skills stay independent (`skill-contracts.toml`):
  neither names the other as a skill to load.
  An earlier version left memory out of the workspace altogether (`c6ce25f`).
- **A command to distill the memory.**
  Keeping `MEMORY.md` current is one of the Chief of Staff's main jobs,
  done as things change,
  not when the owner runs a command,
  so it is in `cos/AGENTS.md`
  and there is no `/distill`.
- **Ordinary work inside a workspace.**
  The workspace's own `AGENTS.md` covers that,
  so the skill loads only to create, join, or change one.

## Decisions

- **Three layers: environment, repositories, agent context.**
  They change at different speeds and for different reasons,
  so deciding the layer first
  tells an agent what to edit and how the change spreads.
- **The owner is not in the blueprint.**
  Everything tracked is the same for every workspace,
  so the team shares one layout;
  what is one person's is git-ignored.
- **Workspaces never share files.**
  They meet at the remotes of the repositories,
  so a workspace can be made for one task and thrown away.
- **Harness-neutral.**
  The blueprint holds the agent context
  for every harness the team uses,
  and each owner runs their own.
  pi as the only harness was an experiment (`4bbd309`).
  Skills live once in `.agents/skills/`,
  and each harness's MCP configuration carries the same servers,
  so workspace-level skills can rely on them whichever harness runs.
- **A Chief of Staff and ephemeral task worktrees.**
  The owner talks with one agent in `cos/`,
  which keeps the long-term context across repositories
  and delegates each task to a worker,
  a subagent that works only in that task's worktrees.
  The Chief of Staff does no feature work,
  so its context stays on the whole picture.
  `repositories/` holds clean clones that are only read,
  and every change happens in `worktrees/`,
  created for a task and removed when it is done.
  The convention this came from was written for opencode;
  everything harness-specific in it was dropped,
  so the workspace stays harness-neutral.
- **The memory is the owner's, not the blueprint's.**
  `cos/AGENTS.md` is shared,
  so every Chief of Staff works the same way,
  but `cos/memory/` is git-ignored:
  what one Chief of Staff remembers belongs to its workspace,
  like the clones and worktrees.
- **Worktrees through scripts.**
  `bin/create-worktree` and `bin/cleanup-worktree`
  replace the commands `AGENTS.md` used to spell out,
  since creating and removing a worktree has one right answer.
  Cleanup refuses a worktree with uncommitted changes
  or commits on no remote branch,
  so throwing worktrees away never loses work.
  They moved from `.worktrees/` to a visible `worktrees/`.
- **No launcher.**
  Without isolation,
  a launcher would only load `.envrc.local`,
  which direnv already does.
