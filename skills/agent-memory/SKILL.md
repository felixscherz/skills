---
name: agent-memory
description: Use at the start of work on a project that has an agent memory - a git repository of notes the user's agents keep for each other, whose folder your instructions name, such as an AGENTS.md - before work where earlier sessions, open work, findings, decisions, dead ends, or the project's direction might apply, when the user asks what was done or is still open, such as "what did we do yesterday" or "what are the open tickets this week", at the end of a piece of work, and whenever you learn something about the project that cost effort to find and the code does not show. Also to set up an agent memory in a given folder, for dreaming sessions on one ("dream on the agent memory", "prune the agent memory"), and to distill memory into a project's docs. Not for the user's personal notes and preferences (second-brain), docs written for people, or the state of the current session.
metadata:
  depends-on: unslop
---

# Agent memory

An agent memory is a git repository of Markdown notes
that the user's agents working on a project read and write,
so each session starts from what earlier ones did.
It holds what was done and what is still open,
and what agents learned about the project
that the code does not tell:
why things are the way they are,
how parts connect across repositories,
what was tried and failed,
and where the project is going.

Its readers are other agents,
not people.
That is why it is separate from the project's docs:
it may hold dead ends, guesses, and half-finished explorations
that would make docs worse.
Distilling memory into docs is a separate step
the user asks for.

It is the user's memory, not the team's.
Knowledge a team should share
belongs in the codebase:
its docs, its decision records,
or a lint rule that encodes it.

## Start from its root

You start from the memory's root folder,
which the instructions you were given name,
usually an `AGENTS.md` the harness loaded into your context.
Where the memory lives,
how it gets there,
and how changes reach other agents
are decided by whoever named it, not by this skill.

When no root is named,
ask the user whether the project has a memory and where,
and work without one until they answer.
Do not search for one,
and do not create one unless they ask
(see [references/setup.md](references/setup.md)).

The memory's `MEMORY.md` is the entry point,
and you keep it up to date.
It says where things stand now,
points to the day notes of recent sessions,
and says how this particular memory is organized
and any rules of its own.
Those rules win over the defaults in this skill,
and so do the instructions that named the memory.
An older memory may use `README.md` as its entry point;
treat it as `MEMORY.md`,
and offer the user to rename it.

## Read

1. Read `<root>/MEMORY.md`.
2. For a question about earlier sessions,
   such as what was done yesterday,
   read the day notes it points to,
   or the ones in `days/` for the dates asked about.
3. Read the direction notes
   and the notes on the areas your work touches.
   Find more by searching:
   `grep -ril <term> <root>`,
   or by frontmatter,
   such as `grep -rl 'concerns:.*performance' <root>`.
4. Before you rely on a note,
   check its claims against the code.
   The code is the truth;
   a note is what someone believed on its `last_verified` date.
   When a note is wrong,
   fix it (see Write).

## Write

At the end of a piece of work,
record it:

- In today's day note,
  `days/<YYYY-MM-DD>.md`,
  add what was asked,
  what was done,
  what was decided,
  and what is left open,
  linking the tickets, PRs, and commits involved.
  Several sessions on one day share the note,
  one section each.
- In `MEMORY.md`,
  bring "Now" up to date:
  the open work and open tickets,
  each as a link with one line,
  with done items removed;
  and link today's day note under "Recent days".

Also write down what cost effort to find out
and what the code does not tell:

- why something is the way it is,
  and what was decided against
- how parts connect across repositories
- what you tried that did not work, and why
- traps that cost you time
- open questions you could not answer

Do not restate the code,
or copy what another system already holds
(issues, PRs, CI);
point at it instead.

The memory is not reviewed the way code is,
so take care what goes in:

- Never write secrets:
  credentials, tokens,
  or the contents of `.env` files.
- No personal data:
  nothing about people beyond what the work needs,
  and no customer or production data copied into a note.
- Mark a guess as a guess.
  A claim you did not check against the code
  says so,
  so the next agent does not take it as fact.

How:

- Follow [references/notes.md](references/notes.md)
  for note types, frontmatter, filenames, and links.
- Prefer a new note over growing an existing one,
  and edit existing notes in small, focused changes.
  Many agents write here,
  and small files merge cleanly.
- Fix a wrong note in place
  and set `last_verified`.
  Do not leave a correction as a second note
  next to the wrong one.
- Direction notes belong to the user.
  To propose a change of direction,
  write a question note
  and tell the user.
- When a new note starts a new area,
  link it from `MEMORY.md`.
- Commit each change in the memory,
  with a message that says what you learned:

  ```sh
  git -C <root> add <files>
  git -C <root> commit -m "<type>: <what you learned>"
  ```

  When to pull and push
  comes from the instructions that named the memory;
  when they say nothing,
  do not push.
- When two agents' changes to a note conflict,
  keep both sides' facts
  and resolve it in the note;
  never force-push.

Tell the user in one line
which notes you wrote or changed.

## Not part of this

- The user's personal notes, preferences, and decisions
  about how they work go to `second-brain`.
  A fact about the project goes here.
- The scratch state of the current session,
  such as a plan or a todo list,
  belongs in the session.
  What was done and what is left open
  goes into the day note when the piece of work ends.
- Knowledge the team shares
  goes into the codebase, not the memory.
- Docs for people stay in the project's docs.

## Details

Load only what the step needs:

- [references/notes.md](references/notes.md) - note types, frontmatter, filenames, links, keeping notes correct
- [references/dream.md](references/dream.md) - dreaming: verify, merge, link, prune,
  and propose direction; when the user asks to dream on the memory
- [references/distill.md](references/distill.md) - turning memory into docs for people,
  when the user asks
- [references/setup.md](references/setup.md) - creating a memory
  in a folder the user gives,
  when the user asks
- `templates/MEMORY.md` - the entry point skeleton for a new memory
