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
- **An agent memory.**
  A workspace is environment, repositories, and agent context;
  a blueprint that wants a memory
  adds it as a repository and tells agents about it
  in its `AGENTS.md` (`c6ce25f`).
  The two stay independent (`skill-contracts.toml`).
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
- **No launcher.**
  Without isolation,
  a launcher would only load `.envrc.local`,
  which direnv already does.
