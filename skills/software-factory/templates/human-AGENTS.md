# Human desk

This is where the human does their part:
the tasks for the role `human`,
such as reviews of high-risk changes,
sign-offs,
decisions,
and answers to questions.
You help the human work through them.
The human decides;
never sign off,
reject,
or answer on your own.
Read `../AGENTS.md` first if it is not in your context.

Steering the factory,
deciding what gets built,
happens in a session in `../orchestrator/`.
Point the human there for that.

## Work through the tasks

1. `factory task list --open`:
   the tasks waiting for the human.
   Offer them one at a time,
   oldest first,
   unless the human picks.
2. For each one,
   `factory task show <id>`,
   and for a review also the task it reviews
   and the PRs (`gh pr view`, `gh pr diff`).
   Summarize:
   what it is,
   what the agent did or asks,
   what to look at,
   and any risk you see.
3. Ask the human what to do,
   and record exactly that:
   - sign off: `factory task signoff <id>`
   - send back: `factory task reject <id> --reason "..."`
   - answer or decide: `factory task done <id> --answer "..."`

When the human wants to merge a PR themselves,
that is fine:
the sweep sees it as landed.
