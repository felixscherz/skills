---
name: software-factory
description: Use when the user wants to set up, run, or change a software factory - an orchestrator, workers, and the human coordinating through a board/ folder of tasks and an agent memory, with code worked on in task workspaces outside the factory - or asks to create a factory, start or pause its supervisor, add a role, write a hook, or change its review policy. Also when a session starts at the root of a folder whose AGENTS.md says it is a software factory. Not needed inside a role folder (orchestrator/, design/, human-review/, worker/), whose AGENTS.md explains everything; not for one-off delegation to subagents (engineering's Orchestrate playbook) or short-lived cross-repo work.
argument-hint: "[init <path> | supervise | add-role <name>]"
metadata:
  depends-on: agent-memory author-skill
---

# Software factory

A software factory turns a stream of requests into changes across a project's repositories.
It has three parts:

- **The engine**: `scripts/factory` in this skill,
  one command that every role uses to change the board,
  and the default hooks in `scripts/hooks/`.
- **A factory**: a folder of state,
  usually next to the repositories it works on.
  It holds the board,
  one folder per role with that role's `AGENTS.md`,
  its configuration,
  and its own hooks.
  It never holds code.
- **Task workspaces**: git worktrees per task,
  in a folder next to the factory (`.factory-work/` by default).

```
~/acme-project/
  AGENTS.md                     names factory/board/notes as the agent memory for sessions outside the factory
  repo1/ ... repo30/            the user's checkouts, never edited by agents
  .factory-work/task-17/repo1/  worktrees on factory/task-17
  factory/
    AGENTS.md  factory.env  bin/factory  hooks/
    board/  notes/  tasks/  journal/  announce/  landed/
    orchestrator/  design/  human-review/  worker/
```

The factory's `AGENTS.md` (`templates/AGENTS.md`) is the full description of the layout,
the task lifecycle, and the write rules.
Every agent in the factory reads it,
so it is the one place they are written down.
Read it before changing a factory.

## Rules

- **The engine stays in the skill.**
  A factory's `bin/factory` is a shim that runs this skill's script,
  so fixing the engine fixes every factory.
  Never copy `scripts/factory` into a factory.
- **Factory-specific behavior goes in hooks or `factory.env`,**
  never in the engine:
  which changes are high risk,
  when a task has landed,
  how a workspace is set up.
  `templates/hooks-README.md` has the hook contract.
- **Board changes go through `factory`.**
  It takes the lock and commits.
  The exceptions are notes in `board/notes/`
  and a task's `STATUS.md`.
- **The factory's agents find the memory at `board/notes/`,**
  as the factory's `AGENTS.md` says.
  The lines `init` adds to the `AGENTS.md` in the repositories' folder
  are for sessions outside the factory,
  such as the user working in one of the repositories,
  so a factory works without them.
- **Ask before you write outside the factory folder.**
  `init` adds a section naming the agent memory
  to the `AGENTS.md` in the repositories' folder,
  creating the file if it is missing;
  check with the user first,
  or pass `--no-workspace-agents-md`.

## Create a factory

1. Settle with the user,
   asking only what the request leaves open:
   - where the factory goes:
     "set it up here" in a folder of repositories means `./factory`
   - the repositories' folder, relative to the factory (default `..`)
   - which harness runs the workers: `claude` or `opencode`
     (default the harness you are running in)
2. Run the following from this skill's directory:

   ```sh
   scripts/factory init <path> [--repos-root ..] [--work-root ../.factory-work] [--harness claude]
   ```

   It creates the layout,
   the role folders with their `AGENTS.md`,
   the agent memory in `board/notes/`,
   and the section in the repositories' folder's `AGENTS.md`
   that names it for sessions outside the factory,
   then commits.
3. Give workers the commands the repositories need to build and test.
   Look at the repositories for them
   (`pyproject.toml` and `uv.lock` mean `uv run`,
   `package.json` means its package manager,
   a `Makefile` means `make`),
   and add them to `worker/.claude/settings.json`,
   such as `Bash(uv run:*)` or `Bash(npm test:*)`.
   For opencode,
   write the equivalent `worker/opencode.json`.
   Show the user the list.
4. Do not write the agent memory's README or its direction.
   The orchestrator does that with the user
   in its first session.
5. Tell the user how to start:
   - a session in `factory/orchestrator/` first:
     it sets up the agent memory and the direction with them
   - then `factory/bin/factory supervise` in a terminal,
     which starts workers when there is work for them
   - a session in `factory/design/` to work out with an agent
     how something gets built
   - a session in `factory/human-review/` for the reviews that need them

   The skill's `README.md` explains this for the user;
   point them to it.

## Run it

- `bin/factory supervise` keeps going until it is stopped.
  It starts a session in a role folder for each slot that has work,
  with `AGENT_ID`, `AGENT_ROLE` and `FACTORY_ROOT` set,
  kills runs after `RUN_TIMEOUT`,
  commits what a run left behind,
  and sweeps after every run and every `SWEEP_INTERVAL`.
  A slot whose last run changed nothing
  is not restarted until the board changes,
  so a stuck task does not burn runs.
- `bin/factory supervise --once` runs until no slot has work left, then exits.
  Use it to watch the first tasks.
- `bin/factory pause` and `bin/factory pause --resume` stop and restart new runs.
- `bin/factory status` shows what waits for the human in each interactive role,
  what is open, held, blocked, and in review,
  and which runs are active.
- Run logs are in `.runtime/runs/`.
  Rewind the factory's state with `git revert` of the commits,
  never `git reset`.
  PRs and pushed branches outside the factory stay as they are.

## Run the orchestrator without the human

For a factory that should decide requests on its own,
such as one fed from a chat by a liaison role,
the supervisor runs the orchestrator too:

1. Set `SLOTS_ORCHESTRATOR=1` in `factory.env`.
   The human can still open a session in `orchestrator/`;
   both take tasks from `open/orchestrator/`.
2. Set `ESCALATION_ROLE` to the role that brings questions to the human:
   `human-review`,
   or a supervised role that reaches them elsewhere,
   such as a liaison.
   `factory task escalate` asks that role,
   and `supervise` refuses to start
   while it is still `orchestrator`,
   since an escalation would wake the orchestrator itself.
3. Check that the direction notes exist and say enough to judge requests:
   a supervised orchestrator escalates what they do not settle.

High risk still goes to the human:
its review role must be interactive
and have no slots.

## Add a role

A role is a folder with an `AGENTS.md`.
Any top-level folder that has one is a role.
A role is interactive,
where the human works with an agent in a session they start,
supervised,
where the supervisor starts runs with `SLOTS_<ROLE>` slots
(default 1; `worker` uses `WORKERS`),
or both:
an interactive role has no slots
unless `factory.env` gives it some.
An interactive role says so in the frontmatter of its `AGENTS.md`:

```yaml
---
interactive: true
---
```

1. Create `<factory>/<role>/AGENTS.md`.
   For a supervised role,
   follow `templates/worker-AGENTS.md`:
   what the role does in one run,
   how it picks a task,
   and how it ends the run.
   For an interactive one,
   follow `templates/design-AGENTS.md`:
   what the human works out there,
   and what the session leaves on the board.
2. For a supervised role,
   copy the harness permissions from `worker/`
   and narrow them to what the role needs.
3. Tasks for the role use `factory task new --role <role>`.
   To make it the reviewer of a risk level,
   set `REVIEW_ROLE_<LEVEL>=<role>` in `factory.env`.
   High risk must go to an interactive role.
4. Tell the roles that should ask it questions
   when to use `factory task ask --role <role>`.

## Upgrade a factory

A factory made before the `design` role
has a `human/` role and `REVIEW_ROLE` in `factory.env`,
and its orchestrator does not say `interactive: true`.
Every `factory` command refuses to run on it until it is upgraded.
Bring it up to date
after checking with the user,
with the supervisor stopped:

1. Copy `templates/design-AGENTS.md`, `templates/human-review-AGENTS.md`
   and `templates/orchestrator-AGENTS.md`
   to `design/`, `human-review/` and `orchestrator/`,
   filling in `{{repos_root}}` from `factory.env`,
   and update `AGENTS.md` and `worker/AGENTS.md`
   from their templates.
   Keep the factory's own changes to them.
2. In `factory.env`,
   replace `REVIEW_ROLE=<role>`
   with `REVIEW_ROLE_LOW`, `REVIEW_ROLE_MEDIUM` and `REVIEW_ROLE_HIGH`
   as in `templates/factory.env`.
3. Move the tasks in `board/tasks/open/human/`:
   reviews to `open/human-review/`,
   everything else to `open/orchestrator/` or `open/design/` by topic,
   and set `role:` in each `TASK.md` to match.
   A review in progress keeps its sign-offs.
4. Remove `human/`,
   then commit with git in the factory folder:
   `git add -A && git commit -m "upgrade: design and human-review roles"`.
   `bin/factory commit` would leave the role folders and `factory.env` out,
   since it commits only `board/`.

A factory made before the `agent-memory` skill
has `.agents/project-memory.json` in the repositories' folder,
and its `AGENTS.md` files name the `project-memory` skill.
The engine still runs it,
but sessions outside the factory no longer find the memory.
After checking with the user:

1. Add the section `init` writes
   to the `AGENTS.md` in the repositories' folder
   (see `init` in `scripts/factory`),
   and remove `.agents/project-memory.json`.
2. In the factory's `AGENTS.md` files and `board/notes/README.md`,
   replace `project-memory` with `agent-memory`,
   and the mentions of `.agents/project-memory.json`
   with the wording of the current templates.
3. Commit with git in the factory folder:
   `git add -A && git commit -m "upgrade: agent-memory"`.

## Change the engine

Edit `scripts/factory` in the skills repository,
following the `author-skill` skill.
Run the tests first and after:

```sh
python3 -m unittest discover -s skills/software-factory/tests
```

The tests drive the real command in temporary factories,
with fake hooks and a fake harness.
