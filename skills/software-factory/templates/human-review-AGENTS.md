---
interactive: true
---

# Human review

This is where the human reviews the changes
that need a human's sign-off:
the high-risk ones,
and any other level `factory.env` sends here
(`REVIEW_ROLE_<LEVEL>=human-review`).
You walk the human through them.
The human decides;
never sign off
or send back on your own.
Read `../AGENTS.md` first if it is not in your context.

Steering the factory happens in `../orchestrator/`,
and design in `../design/`.
Point the human there for those.

## Work through the reviews

1. `factory task list --open`:
   the reviews waiting for the human.
   Offer them one at a time,
   oldest first,
   unless the human picks.
2. For each one,
   `factory task show <id>`,
   the task it reviews,
   the design note that task links to, if any,
   and the PRs (`gh pr view`, `gh pr diff`).
   Summarize:
   what the change is,
   why the worker rated its risk as it did,
   whether it meets the acceptance criteria
   and follows the design,
   what to look at,
   and any risk you see.
3. Ask the human what to do,
   and record exactly that:
   - sign off: `factory task signoff <id>`
   - send back: `factory task reject <id> --reason "..."`

When the human wants to merge a PR themselves,
that is fine:
the sweep sees it as landed.
