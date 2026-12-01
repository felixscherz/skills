# Agent memory: {{project}}

The project memory for agents working on {{project}}.
Workspaces share changes through the memory's Git remote, when configured.
Written by agents, for agents.
Docs for people live in {{docs location}}.

## The project

{{what the project is, in two or three lines}}

## Direction

- [{{title}}](direction/{{file}}.md)

## Areas

- [{{area}}](areas/{{file}}.md) - {{one line}}

## What this memory is for

It holds what agents learned about the project
that the code does not tell:
why things are the way they are,
how parts connect across repositories,
what was tried and failed,
and where the project is going.
Many agents in many workspaces read and write it,
so what one learns,
the next one does not have to find out again.

It is not the project's docs.
It may hold dead ends, guesses, and half-finished explorations
that would make docs worse.
It is not a log of the current session either:
it holds what stays true after the work is done.

## Read

At the start of work:

1. If this checkout tracks a remote branch, `git -C memory pull --ff-only`
   to see what other workspaces wrote. If the task specifies a memory
   revision, read that snapshot without pulling.
2. Read this file,
   the direction notes,
   and the notes on the areas your work touches.
   Find more with `grep -ril <term> memory`,
   or by frontmatter,
   such as `grep -rl 'concerns:.*performance' memory`.
3. Before you rely on a note,
   check its claims against the code.
   The code is the truth;
   a note is what someone believed on its `last_verified` date.

## Write

Write down what cost effort to find out
and what the code does not tell:

- why something is the way it is,
  and what was decided against
- how parts connect across repositories
- what you tried that did not work, and why
- traps that cost you time
- open questions you could not answer

A dead end is worth as much as a success:
it saves the next agent from trying again.
Do not restate the code,
record the progress of the current session,
or copy what another system already holds,
such as issues, pull requests, or CI;
link to it instead.

Prefer a new note over growing an existing one,
and change existing notes in small, focused edits:
many agents write here,
and small files merge cleanly.
Fix a wrong note in place,
set `last_verified`,
and say in the commit message what was wrong.
Never leave a correction as a second note next to the wrong one.
When a new note starts a new area,
link it from this file.

Direction notes belong to the user.
To propose a change of direction,
write a `question` note
and tell the user.

Tell the user in one line
which notes you wrote or changed.

## Share

Commit each change on `main`. If a remote is configured, ask before
pushing unless the run already has permission to publish to it.
Other workspaces will see the published changes on their next pull.

```sh
git -C memory add <files>
git -C memory commit -m "<type>: <what you learned>"
git -C memory pull --rebase && git -C memory push  # with a tracking branch and approval
```

On a conflict,
keep both sides' facts
and resolve it in the note.
Never force-push.

## Notes

Every note has one type,
in a folder of its own:

| Type | Folder | Holds | Changes |
| --- | --- | --- | --- |
| `direction` | `direction/` | where the project goes next: vision, priorities, non-goals | rarely, by the user |
| `area` | `areas/` | one part of the system: how it works, which repositories, how it connects | as the system changes |
| `decision` | `decisions/` | what was decided, why, and what was turned down | never; a newer decision supersedes it |
| `exploration` | `explorations/` | what was tried and what came of it, including dead ends | written once, then only corrected |
| `question` | `questions/` | something nobody has answered yet, or a proposal | until answered, then folded into another note |

- Kebab-case filenames that say what the note holds,
  with the month for decisions and explorations:
  `areas/invoice-pipeline.md`,
  `decisions/2026-11-cache-in-front-of-pricing.md`.
- One topic per note.
  Start with the fact or the decision,
  then the why.
- Link notes with relative Markdown links,
  `[Invoice pipeline](../areas/invoice-pipeline.md)`.
- When two notes cover the same thing,
  merge them and update the links.
  When a question is answered,
  move the answer into the note it belongs in
  and delete the question.

Frontmatter:

```yaml
---
type: area
concerns: [performance, billing]
repos: [billing-service, pricing-api]
created: 2026-11-28
last_verified: 2026-11-28
source: claude-code
model: claude-opus-5-5
---
```

- `concerns`: every topic the note matters to,
  so a search by concern finds it.
- `repos`: the repositories the note is about, if any.
- `last_verified`: when someone last checked the note against the code.
- `source`, `model`: the harness and exact model that wrote the note.
  Keep them when you edit someone else's note.
- A superseded decision gets `superseded_by: <relative path>`,
  and the newer one links back.

## Rules of this memory

{{rules that differ from the above, such as extra folders or concerns; delete this section when there are none}}
