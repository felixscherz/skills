# Where each harness keeps its sessions

Where and how a harness stores its sessions
changes between versions.
Treat the paths, tables, and keys below as where to start,
and check them against what is on the machine.
When the instructions you were given
name other places for a harness,
such as another data directory,
use those.

Open every store read-only.
Never read a harness's credential, auth, or account files and tables,
even when they sit next to the sessions.

Below,
`<root>` is a folder whose sessions are in scope,
as an absolute path,
and `<term>` is what you search for.

## Claude Code

One JSONL file per session,
in a folder per working directory:
`~/.claude/projects/<folder>/<session-id>.jsonl`,
where the folder is the working directory's path
with `/` and `.` replaced by `-`.
A session's subagents are in
`<folder>/<session-id>/subagents/agent-*.jsonl`.

Each line is one record.
The conversation is in the records of `type` `user` and `assistant`:
`.message.content` is a string,
or a list of blocks of type `text`, `tool_use`, `tool_result`, and `thinking`.
Records carry `timestamp`, `cwd`, and `gitBranch`;
a record of type `ai-title` holds the session's title.

Find the sessions of a folder,
including folders below it:

```sh
rg -l --glob '*.jsonl' '"cwd":"<root>' ~/.claude/projects
```

List them with date, ID, and title:

```sh
for f in <files>; do
  printf '%s %s %s\n' \
    "$(jq -r 'select(.timestamp) | .timestamp[0:16]' "$f" | head -1)" \
    "$(basename "$f" .jsonl)" \
    "$(jq -r 'select(.type=="ai-title") | .aiTitle' "$f" | tail -1)"
done | sort
```

Search:

```sh
rg -i -o --glob '*.jsonl' '.{0,100}<term>.{0,100}' ~/.claude/projects/<folder>
```

Read the conversation without tool calls and their output:

```sh
jq -r 'select(.type=="user" or .type=="assistant")
  | .message as $m
  | (if ($m.content|type)=="string" then $m.content
     else ([$m.content[] | select(.type=="text") | .text] | join("\n")) end) as $t
  | select($t != "")
  | "[\(.timestamp[0:16]) \($m.role)] \($t)"' <file>
```

## Codex

One JSONL rollout per session,
in `~/.codex/sessions/<YYYY>/<MM>/<DD>/rollout-<time>-<id>.jsonl`.
The sessions are indexed in the `threads` table
of `~/.codex/state_<n>.sqlite`
(`ls ~/.codex/state_*.sqlite` for the current one):
`id`, `cwd`, `title`,
`created_at` in Unix seconds,
`rollout_path`,
and `source`,
which is `cli`, `vscode`, or `exec` for a top-level session
and JSON for a subagent.

List the sessions of a folder:

```sh
sqlite3 -readonly ~/.codex/state_<n>.sqlite \
  "select datetime(created_at,'unixepoch'), id, title, rollout_path from threads
   where (cwd = '<root>' or cwd like '<root>/%')
     and source in ('cli','vscode','exec')
   order by created_at desc"
```

Without the database,
the first record of each rollout is a `session_meta`
whose `payload.cwd` is the working directory:
`rg -l --glob '*.jsonl' '"cwd":"<root>' ~/.codex/sessions`.

Search:

```sh
rg -i -o --glob '*.jsonl' '.{0,100}<term>.{0,100}' ~/.codex/sessions
```

Read the conversation.
Messages are `response_item` records with `payload.type` `message`;
user messages that start with `<`
are instructions and context the harness injected:

```sh
jq -r 'select(.type=="response_item" and .payload.type=="message"
    and (.payload.role=="user" or .payload.role=="assistant"))
  | "[\(.timestamp[0:16]) \(.payload.role)] \([.payload.content[]? | .text // empty] | join("\n"))"' <rollout>
```

## opencode

One SQLite database,
`~/.local/share/opencode/opencode.db`
(under `$XDG_DATA_HOME` when that is set).
An opencode server started with its own data directory
keeps its own database there.

Newer versions keep sessions in `session_v2`,
`session_message`, and `session_part`;
older ones in `session`, `message`, and `part`.
A database being migrated has both,
so check which tables hold the dates you need.

In the newer tables:

- `session_v2`: `id`, `directory`, `title`,
  `parent_id`, set for a subagent's session,
  and `time_created` in Unix milliseconds.
- `session_message`: `session_id`, `type`,
  such as `user` or `assistant`,
  and `data`, JSON with the user's text at `$.text`.
- `session_part`: `session_id`, `type`,
  such as `text`, `tool`, or `reasoning`,
  and `data`, JSON with the agent's text at `$.text`.

List the sessions of a folder:

```sh
sqlite3 -readonly ~/.local/share/opencode/opencode.db \
  "select datetime(time_created/1000,'unixepoch'), id, title from session_v2
   where (directory = '<root>' or directory like '<root>/%')
     and parent_id is null
   order by time_created desc"
```

Search what was said:

```sh
sqlite3 -readonly ~/.local/share/opencode/opencode.db \
  "select session_id, substr(json_extract(data,'$.text'),1,200) from session_message
   where type='user' and json_extract(data,'$.text') like '%<term>%'
   union all
   select session_id, substr(json_extract(data,'$.text'),1,200) from session_part
   where type='text' and json_extract(data,'$.text') like '%<term>%'"
```

Read the conversation of one session:

```sh
sqlite3 -readonly ~/.local/share/opencode/opencode.db \
  "select datetime(time_created/1000,'unixepoch') t, 'user', json_extract(data,'$.text')
   from session_message where session_id='<id>' and type='user'
   union all
   select datetime(time_created/1000,'unixepoch'), 'assistant', json_extract(data,'$.text')
   from session_part where session_id='<id>' and type='text'
   order by 1"
```

In the older tables,
`session` has `directory` and `parent_id` like `session_v2`,
the role is at `$.role` in `message.data`,
and the text at `$.text` in `part.data`
where `$.type` is `text`.
