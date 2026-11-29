# Reading opencode sessions

opencode keeps sessions on the server that ran them,
and the user runs more than one server.
Read sessions through the `opencode` CLI,
pointed at the server the user named in the scope,
and never through a data directory or database on disk:
its location differs per server,
and it holds credentials next to the sessions.

## Pick the server

Pass `--server <url>` with every command,
using the URL the user gave.
When they chose the default background service,
leave the flag out.
When they gave several servers,
read each one separately
and record which server each session came from.

## List and export

- `opencode session list --format json -n <count>`
  lists the top-level sessions of the project in the current directory,
  newest first.
  Run it from each project directory in scope.
  To list across projects,
  `opencode api` calls the server's API directly;
  run `opencode api --help`
  and find the session operations in the server's API.
- `opencode session export <session-id>`
  prints one session as JSON.
  `--sanitize` redacts sensitive transcript and file data.
  Before relying on it,
  export one session both ways
  and check whether the sanitized one still holds the user's prompts
  and the agent's messages.
  If it does, use it.

## Reduce each export

The export is large,
so never read it raw.
Before reading any content,
print only the structure of one export,
such as its key paths and value types,
and find where these sit:
the user's prompts,
the agent's messages,
tool calls and their errors,
skill loads,
interrupts,
and child sessions (subagents).

Then write a small script in the scratch directory
that reduces an export to the same timeline
that `../scripts/claude-code-sessions digest` prints,
and run it on every session in scope.
Say in the report
that this reduction was improvised,
so the user knows a shared script for opencode is still missing.
