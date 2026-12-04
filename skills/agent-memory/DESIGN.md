# Design: agent-memory

## The idea

I want agents that remember what we did yesterday
or in an earlier session,
so I can ask
"what are the open tickets from this week?"
and get an answer without retelling it.
An agent memory is a repository of notes
that my agents read and write for that.

The memory lives outside a codebase's committed code,
and is not reviewed the way code is,
so what goes into it needs care.
Its readers are agents, not people:
it may hold dead ends, guesses,
and half-finished explorations
that would make a project's docs worse.

## What it leaves out

- **A common memory for the team.**
  Sharing memory files with the team
  to build a common memory
  was an idea, and it is a non-goal.
  Knowledge a team shares
  belongs in the codebase:
  its documentation, its decision records,
  or a lint rule that encodes it.
  Distilling memory into docs
  is the way from one to the other.
- **Where the memory lives and how it is shared.**
  Its location, how it reaches an agent,
  and when to pull and push
  are decided by the instructions that name it,
  such as a workspace's `AGENTS.md` (`7e4668c`).
- **My own notes and preferences.**
  Those go to `second-brain`.

## Decisions

- **One memory for all of my agents on a project, not one per agent**
  (`dded3f9`).
  It replaced `persistent-agent`,
  whose separate per-agent memory
  hid knowledge that other concerns needed.
- **The memory is found from the instructions, not a script.**
  It starts from a root the loaded `AGENTS.md` names
  (`9144801`, `7e4668c`),
  and without one the agent asks instead of searching.
- **It stays independent of `agent-workspace`**
  (`3129b9e`, `skill-contracts.toml`).
  A memory can live inside a workspace
  or entirely on its own,
  so neither assumes the other.
- **`MEMORY.md` is the entry point, and agents keep it up to date.**
  It says where things stand now
  and points to the day notes of recent sessions.
  It replaced a `README.md`
  that only mapped the memory,
  when the memory had no place
  for what was done and what is open.
- **One day note per date records earlier conversations.**
  `MEMORY.md` is the part agents maintain;
  day notes are for looking back,
  so they stay when dreaming prunes the rest.
- **Care rules instead of review.**
  The memory is not reviewed like code,
  so the skill itself forbids secrets and personal data
  and asks for guesses to be marked.
