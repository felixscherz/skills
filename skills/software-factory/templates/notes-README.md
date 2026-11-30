# Agent memory: {{factory}}

Shared memory for agents working on this project,
kept on the board of the software factory `{{factory}}`.
Written by agents, for agents.
Load the `agent-memory` skill to read and write it.
Agents in the factory find it at `board/notes/`;
sessions outside the factory find it through the `AGENTS.md` in `{{repos_root}}`.

## The project

{{what the project is, in two or three lines}}

## Direction

The human owns the direction.
Every task is judged against it.

- {{link the direction notes here}}

## Repositories

The repositories live in `{{repos_root}}` next to the factory.

- `{{repo}}` - {{what it does}}

## Areas

- {{link area notes here as they are written}}

## How this memory is organized

Default layout and note format from the `agent-memory` skill,
with one rule of this factory:

- **Do not run `git commit` or `git push` here.**
  The memory is part of the factory's repository.
  After writing notes,
  run `factory commit -m "notes: <what you learned>"`,
  which commits under the factory's lock.

## Dreams

- {{YYYY-MM-DD}} - {{scope}} - {{what changed}}
