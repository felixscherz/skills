# Notes

The defaults for how an agent memory keeps its notes.
A memory's entry point may change them;
its rules win.

## Types

Every note has one type in its frontmatter.

| Type | Holds | Changes |
| --- | --- | --- |
| `direction` | where the project goes next: vision, priorities, non-goals | rarely, by the user |
| `area` | one part of the system: how it works, which repositories, how it connects to the rest | as the system changes |
| `decision` | what was decided, why, and what was turned down | never; a new decision supersedes it |
| `exploration` | what was tried and what came of it, including dead ends | written once, then corrected only |
| `question` | something nobody has answered yet, or a proposal | until answered, then folded into another note |
| `day` | the sessions of one day: what was asked, done, decided, and left open | during that day, then only corrected |

A dead end is worth as much as a success:
it saves the next agent from trying again.
Write what was tried,
how far it got,
and why it stopped.

## Layout

By default, one folder per type:

```
<root>/
  MEMORY.md        entry point: now, recent days, the map
  days/
  direction/
  areas/
  decisions/
  explorations/
  questions/
```

The type in the frontmatter is what counts;
the folder only helps browsing.

## Files

- Kebab-case filenames that say what the note holds:
  `areas/invoice-pipeline.md`,
  `decisions/2026-11-cache-in-front-of-pricing.md`,
  `explorations/2026-11-batch-imports-with-duckdb.md`.
  Date decisions and explorations by month in the name.
  A day note is named by its date alone:
  `days/2026-11-28.md`.
- One topic per note.
  Start with the fact or the decision,
  then the why.
- Link related notes with relative Markdown links,
  `[Invoice pipeline](../areas/invoice-pipeline.md)`,
  so they work in any editor and on a git host.

## Frontmatter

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

- `concerns` - the topics the note matters to,
  so a search by concern finds it.
  Tag every concern the note touches,
  not only the one you work on.
- `repos` - the repositories the note is about, if any.
- `last_verified` - when someone last checked the note against the code.
  Set it when you write the note
  and whenever you confirm or correct it.
- `source`, `model` - who wrote it:
  the harness and the exact model ID.
  Leave them as they are when you edit a note
  someone else wrote.
- A decision superseded by a newer one gets
  `superseded_by: <relative path>`,
  and the newer one links back.

## Keep notes correct

- Fix a wrong note in place,
  and say in the commit message what was wrong.
  The git history keeps the old version.
- When two notes cover the same thing,
  merge them into one
  and update the links to the removed one.
- When a question is answered,
  move the answer into the note it belongs in
  and delete the question.
