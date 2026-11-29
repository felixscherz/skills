# Reading Claude Code sessions

Claude Code stores each session as a JSON Lines transcript
under its projects directory:
`$CLAUDE_CONFIG_DIR/projects` when that variable is set,
otherwise `~/.claude/projects`.
Each project has one folder,
named after its working directory with `/` replaced by `-`,
and each session is `<session-id>.jsonl` in it.
A session's subagents are in `<session-id>/subagents/agent-<id>.jsonl`,
each with a `.meta.json` that gives its type and task.

Claude Code deletes transcripts older than `cleanupPeriodDays`
(30 days by default),
so a longer time range may find nothing older.
Say so in the report when that limits the scope.

## Use the script

`../scripts/claude-code-sessions` does the reading,
so transcripts never have to be opened raw.
Run it with `--help` for the full interface.

- `claude-code-sessions list --since 2026-11-01 --skill engineering --exclude /notes`
  prints one JSON object per session, newest first:
  ID, file, working directory, title, start and end time,
  skills loaded, and counts of prompts, interrupts,
  tool errors, and subagents.
  `--include` and `--exclude` match text in the working directory,
  and can be given more than once.
  `--projects-dir` points at a different projects directory.
- `claude-code-sessions digest <file>`
  prints a compact timeline of one session:
  user prompts, agent messages,
  one line per tool call,
  skill loads, tool errors with their message,
  interrupts, compactions,
  and the session's subagents.
  `--max-chars` truncates each message,
  1500 characters by default.
  It works on a subagent's file too.

Exclude projects in `list`,
so their sessions are never digested.

## When the script misses something

The script reads a few fields
and skips everything else.
When a finding needs more,
such as a tool's full output,
read the record with `jq` and only that record.
The fields the script relies on:

- `type`: `user`, `assistant`, `ai-title` (with `aiTitle`), and others it skips.
- `message.content`: a string, or a list of blocks
  of type `text`, `tool_use` (`name`, `input`),
  and `tool_result` (`tool_use_id`, `content`, `is_error`).
- A skill load arrives as a user text block starting
  `Base directory for this skill:`,
  followed by the skill's path.
- An interrupt is a user text block starting
  `[Request interrupted by user`.

When the format has changed and the script is wrong,
say so in the report
rather than working around it silently.
