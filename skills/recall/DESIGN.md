# Design: recall

## The idea

I want agents that remember what we did yesterday
or in an earlier session,
so I can ask
"what are the open tickets from this week?"
and get an answer without retelling it.

The harnesses already keep every session, word for word,
so the memory is the sessions themselves,
and remembering is looking something up in them.
`recall` is that lookup;
`setup-memory` makes sure the sessions are kept
and says which of them belong to a project.

This follows the bitter lesson for agent memory
(Arjun Kumar, Hatchery, December 2026,
https://hatchery.build/blog/the-bitter-lesson-for-agent-memory):
an agent that searches an untouched log of past sessions
matched or beat memory systems that compress what they store
into facts, summaries, or a wiki,
at a fraction of the cost,
and does better the stronger the model gets.
Compressing at write time decides what will matter
before anyone knows the question;
searching at read time decides it with the question in hand.
A wiki on top of the log added nothing for the strongest models,
and only helped weaker ones.

## What it leaves out

- **Writing anything down.**
  No notes, day notes, `MEMORY.md`, or wiki.
  `agent-memory`, which this replaced,
  had agents keep a git repository of typed notes
  and prune it in dreaming sessions;
  that was the compression the article argues against,
  and it gave the skill no action of its own.
- **Turning memory into docs.**
  Docs for people are written from the code
  and, where it helps, from what `recall` finds.
- **Sessions from other machines,
  and an archive or index of the sessions.**
  Local only for now:
  `recall` reads the stores the harnesses keep on this machine.
  Copying them elsewhere would also move
  the secrets they hold.
- **A memory for the team.**
  Knowledge a team shares
  belongs in the codebase:
  its docs, its decision records,
  or a lint rule that encodes it.
- **My own notes and preferences.**
  Those go to `second-brain`.

## Decisions

- **Replaces `agent-memory`, split in two.**
  `recall` is triggered by the situation where memory matters,
  a question about the past;
  `setup-memory` is user-invoked,
  the setup half of a binding and its consumer
  (`skill-design`, `references/interfaces.md`).
- **Every harness on the machine, not only the running one.**
  I work on the same project in Claude Code, Codex, and opencode,
  so a lookup that stays in one harness misses sessions.
- **Locations as a reference, not a script.**
  Each harness stores sessions its own way,
  and the formats change between versions:
  opencode moved its sessions to new tables
  while this was written.
  A script would break silently on the next change;
  an agent that knows where to start
  and inspects what it finds adapts.
  `session-insights` reads the same stores
  and works them out from scratch each time,
  which suits a rare, deep review;
  `recall` runs often,
  so it starts from known locations.
- **Stores come from the session's environment.**
  Each store is found the way the harness itself finds it,
  such as `opencode debug paths db` or `$CODEX_HOME`,
  never from a fixed path in the home directory.
  I sometimes run a harness with a changed environment,
  such as a project's own opencode database,
  and then want that store searched, not the global one.
  So neither the reference nor the `AGENTS.md` line
  names where a store is.
- **Only each harness's current format.**
  The reference describes how the current version stores sessions,
  such as opencode's `session_v2` tables,
  and leaves out older formats and migrations.
  Sessions in an older format are found by inspecting the store,
  like any other change.
- **Which sessions belong to a project is detected first,
  and written down only when it cannot be.**
  A repository's root and its worktrees are found with git;
  a workspace of several repositories
  gets a line in its `AGENTS.md` from `setup-memory`.
- **The code wins.**
  A session holds what was believed then,
  so a recalled claim is checked against the code and its history
  before the agent relies on it.
- **It stays independent of `agent-workspace`**
  (`skill-contracts.toml`),
  as `agent-memory` did:
  a workspace tells its Chief of Staff
  that its past sessions are its memory,
  without naming these skills.
