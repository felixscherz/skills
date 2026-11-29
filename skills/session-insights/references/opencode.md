# Reading opencode sessions

opencode keeps sessions in a SQLite database
that belongs to the server that ran them,
and the user runs more than one server.
Query the database directly:
it filters many sessions at once,
which exporting them one by one cannot.
Work out the queries yourself
from the schema of the database in front of you,
since it changes between opencode versions.

## Find the database

Ask each server the user named in the scope for its paths:
`opencode debug paths --server <url>`,
or without `--server` for the default background service.
The `db` line is the database.
Never assume a path,
and read each server's database separately,
recording which server each session came from.

## Rules for the database

The same database holds credentials and account data
next to the sessions.

- Open it read-only,
  such as `sqlite3 "file:<path>?mode=ro"`.
- Touch only the tables that hold sessions, messages, and their parts.
  Never read tables for credentials, accounts, auth, or permissions.
- Learn the structure before reading any content:
  table columns,
  the values of type and status columns,
  and the key names inside JSON columns.
  These carry no session content.
- Filter in SQL by time, directory, and skill
  before reading any text,
  so content from sessions out of scope never reaches you.
- Leave out child sessions (those with a parent)
  when listing,
  and read them as the subagents of their parent.

## Where to look

From one opencode version, late 2026.
Treat these as pointers and check them against the schema:

- An older and a newer set of tables can exist side by side,
  such as `session`/`message`/`part`
  and `session_v2`/`session_message`/`session_part`.
  Use the set whose timestamps reach the present;
  the older one may stop at a migration.
- Messages have a type,
  such as `user`, `assistant`, `system`, `compaction`, and `idle`,
  and their content is JSON.
  A user message has its text and the skills the user attached.
  An assistant message has a list of content blocks:
  text, reasoning, and tool calls,
  each with a name and a state holding input, status, and error.
- A skill the agent loaded is a tool call named `skill`.
  Its input names the skill,
  though in some calls the name field is empty.
- An `idle` message records how a turn ended,
  and `interrupted` there means the user interrupted the agent.
- A tool call whose status is `error` is a tool error.

Produce the same view of each session
that `../scripts/claude-code-sessions digest` prints for Claude Code:
prompts, agent messages, one line per tool call,
skill loads, tool errors, and interrupts.
