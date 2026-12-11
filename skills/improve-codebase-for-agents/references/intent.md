# Intent

Checks set a floor;
they do not give direction.
An agent makes many decisions on its own,
and without a written vision it makes them
by copying the code around it
and by guessing.
What closes the gap between an agent's design
and the owner's is intent written down in the repository:
committed next to the code
and reviewed like code,
not kept in someone's head
or in an agent's memory.

## What should be written down

- **Vision, goals, non-goals, and scope.**
  What the software is for,
  who uses it,
  where it is going,
  and what it deliberately does not do.
  Agents add features eagerly;
  a non-goal is often the most useful line in the document.
  How to draft one with the owner,
  what it holds,
  and how to check it
  is in the `vision` skill;
  use it for the vision instead of the rest of this section.
- **Invariants.**
  The rules that must always hold,
  such as "every invoice has exactly one currency"
  or "the API never breaks a published field".
  Writing one down is the floor;
  a test that fails when it breaks is what holds it.
  Each invariant a test can express
  gets one, named after the invariant,
  whose failure message states the invariant
  and points to where it is written down.
- **Primitives and patterns.**
  The core building blocks and the one blessed way
  to do recurring things
  (call another service, add an endpoint, write a migration).
  Without them, agents add parallel implementations.
- **Decisions.**
  Choices future work must respect,
  with their reasons and alternatives,
  as decision records,
  including the ones agreed but not yet built.
- **Project playbooks.**
  Recurring workflows in this repository,
  and why they work.
  Write the why, not only the steps:
  the reasons stay useful
  after the steps are outgrown.
- **Areas agents must not touch.**
  Production config, migrations that have already run,
  published API contracts, generated files,
  anything whose change needs a specific person.
  Write the list down once,
  and back it with a check where one fits:
  CODEOWNERS for review,
  a check that fails when a protected path changes without a label or approval.
  This matters before any move towards background agents.
- **Agent instructions.**
  A short root `AGENTS.md` (or the existing `CLAUDE.md`)
  with the commands,
  the non-obvious rules,
  and a pointer to `CONTEXT.md`.
  `CONTEXT.md` is the index to the documents above,
  stating when to read each.
  Harnesses read per-directory instruction files differently,
  while an index works in all of them,
  so prefer the index,
  and add a per-directory file only for an area
  whose rules apply to every edit there.

Facts an agent discovered while working,
such as a quirk of a dependency,
belong in project memory, not here,
if the project has one.

## How to find gaps

Read what exists first:
README, `AGENTS.md`, `CLAUDE.md`, `CONTEXT.md`, `docs/`,
decision records,
and the descriptions of the most recent issues and PRs.
Then look for each of these:

- **Missing.**
  No document answers "what is this for, and what is it not for?"
  A README that only says how to install
  is not a vision.
- **Incomplete.**
  Goals without non-goals.
  Decisions with no reasons.
  An `AGENTS.md` that lists commands
  but none of the rules a reviewer keeps enforcing.
- **Contradicted by the code.**
  A documented layer the imports ignore,
  a command in the README that no longer exists,
  a decision record the code has moved away from.
  Run the documented commands and follow the documented paths;
  each mismatch is a finding with evidence.
- **Contradicted by the history.**
  Features merged that a non-goal excludes,
  or the same design argument in several PR threads.
  Either the document or the work drifted;
  the owner decides which.
- **Visible in the code as duplication.**
  Two HTTP clients, three ways to read config,
  two names for one concept.
  Usually a primitive nobody wrote down.
  Show the instances.
- **Invariants no test holds.**
  For each written invariant,
  break it in a scratch copy
  and see whether any check fails.
  One that nothing catches
  is a proposal for a test.
  Rules a reviewer keeps enforcing
  are often invariants nobody wrote down.
- **No list of protected areas.**
  Ask what must not change without a specific person,
  and check whether CODEOWNERS or a check already says so.
- **Too much.**
  An `AGENTS.md` so long it restates the README,
  explains general best practice,
  or lists steps a tool could check.
  Every session pays for every line.
  Mark what belongs in a check,
  what belongs in a linked document,
  and what can go.

## Who writes it

The agent cannot know the owner's intent;
it can only infer it.
So when carrying out intent proposals:

- Draft from evidence:
  the README, the code, the history, PR discussions.
  Cite where each statement came from.
- Mark the draft as a draft
  and every inferred statement as a proposal.
- End with the questions only the owner can answer,
  each with the options the evidence suggests.
  Ask about non-goals explicitly;
  they are rarely inferable.
- The owner confirms, edits, or rejects.
  Only then does it go in as decided.

Agent instructions (`AGENTS.md`) and decision records
for choices the code already makes plainly
can be written directly,
with the user's review as for any change.

## Where it goes

Follow what the repository already has.
When it has nothing,
propose this, and let the user decide:

- `AGENTS.md` at the root,
  short, naming the commands
  and pointing to `CONTEXT.md`.
- `CONTEXT.md`:
  a few sentences on what the system does and for whom,
  the vision, goals, non-goals, and invariants
  or links to them,
  and a "Read when" list
  that names a task before each link.
- `docs/adr/` (or the repository's existing folder) for decision records.
- `docs/playbooks/` for project playbooks.
