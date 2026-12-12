# Skill evals

Status: Implemented
Date: 2026-12-12

## Background

The skills in this repository are judged today in two ways:
audits of their text (`docs/evaluations/2026-12-07`)
and reviews of past sessions (`docs/evaluations/2026-12-10`).
Both read what already happened.
Neither can be rerun on a new model, a new harness,
or a revision on a branch.

`skill-design/references/evaluation.md` describes the run that decides
whether a skill earns its place:
each case without the skill, with it,
and with an unrelated skill of about the same length,
judged on a case the skill was not written from.
`capture-eval` turns a session into a Harbor task
and records the skill it exercises under `[metadata]`,
but nothing in this repository holds those tasks or runs them.
Routing has a test set of 66 requests
(`docs/evaluations/2026-12-07/routing-requests.md`),
so far checked only by reading descriptions,
never by running an agent.

This spec adds `evals/`:
runnable Harbor tasks for two questions.
Does a skill load when it should, and only then?
Does a task go better with the skill than without it?

## Reasoning

- **Harbor injects skills per run, not per task.**
  `harbor run --skill <dir>` copies a skill into the agent's skill directory
  (Claude Code: `$CLAUDE_CONFIG_DIR/skills/`;
  opencode: `~/.config/opencode/skills/`).
  One task can therefore run with no skill, with the skill,
  with a control skill, or with every skill,
  and the task files never change.
- **The verifier can see what the agent did.**
  By default the verifier runs in the agent's container,
  and `/logs/agent/` holds the agent's transcript:
  the Claude Code session jsonl under `sessions/projects/-app/`,
  opencode's event stream in `opencode.txt`,
  and the ATIF `trajectory.json` Harbor converts both into.
  A test can read which skills loaded.
  This settles the question `capture-eval/DESIGN.md` left open.
  The spike on 2026-12-12 observed `trajectory.json` in place
  when the verifier runs, under both opencode and Claude Code.
- **Runs are expensive and noisy.**
  Every trial is a real agent run against a paid model,
  and the same case can pass and fail on the same skill.
  So evals run on demand, never as a gate,
  and effect cases run more than once.
- **A failed run must not look like a bad skill.**
  An infrastructure failure or a transcript that cannot be read,
  scored as 0,
  would read as "the skill hurts" or "the skill did not load".
- **The repository is public.**
  Captured tasks can hold code from private repositories.

## Alternatives considered

- **`benchmarks/` as the folder name.**
  The repository already says "evaluation" throughout
  (`docs/evaluations/`, `evaluation.md`, `capture-eval`),
  and "benchmark" suggests a fixed leaderboard
  where these are cases per skill.
- **Skills copied into each task's `environment/`.**
  Duplicates every skill per task,
  drifts from the repository,
  and needs a separate task per arm.
- **Trigger cases generated from one table by a script.**
  Less boilerplate per request,
  but chosen against for now:
  start with hand-written task directories
  and revisit when their number makes the duplication hurt.
- **A run required before integrating a change.**
  `evaluation.md` says no run is required,
  and the cost and noise above make a gate impractical.

## Design

### Model

- **Case**: one Harbor task.
  Its kind is `trigger` or `effect`.
- **Trigger case**:
  the instruction is a user request;
  the test checks which skills the agent loaded.
- **Effect case**:
  a real task where a skill should change the outcome,
  graded by tests (code) or a RewardKit judge (prose).
  Written by `capture-eval`.
- **Arm**: which skills a run gets.
  An arm is a job configuration, never part of a task.
  - `catalog`: every skill in `skills/`, as in real use.
    For trigger cases.
  - `none`: no skills.
    For effect cases, and as the null baseline for trigger cases.
  - `skill`: only the skill the case names.
  - `control`: one unrelated skill of about the same length.
  - `skill@<ref>`: the case's skill from another branch or worktree,
    to compare a revision with the current version.
- **Held-back case**: a case the skill was not written or revised from.
  Only held-back cases decide whether a revision is kept.

### Layout

```
evals/
  README.md
  lib/skill_loads.py
  lib/test_skill_loads.py
  lib/fixtures/               recorded transcripts for the unit tests
  tasks/trigger/<slug>/       Harbor tasks, hand-written
  tasks/effect/<skill>/<slug>/  Harbor tasks, from capture-eval
  lib/trigger_test.sh         the test.sh every trigger case copies
  jobs/agents.toml            agents and their pinned versions
  jobs/controls.toml          the control skill for each skill
scripts/run-evals             builds the job configuration for an arm and runs it
scripts/eval-report
scripts/check-evals
```

Harbor's job output is written outside the repository
or to a gitignored directory.

### Location and contents (NORMATIVE)

- Evals live in `evals/` at the repository root.
- `evals/` holds public cases only.
  Private cases live in a separate private repository;
  job configurations accept additional task paths
  so a run can include them.
- `AGENTS.md` names `evals/tasks/effect/` as where `capture-eval` puts tasks in this repository,
  and says that tasks with private code do not go there.

### Task metadata (NORMATIVE)

Every task's `task.toml` has, under `[metadata]`:

- `kind`: `"trigger"` or `"effect"`.
- `held_back`: `true` or `false`.

A trigger case also has:

- `expect`: the skills that must load, as a list; empty when none should.
- `forbid`: skills that must not load, as a list; may be empty.

An effect case also has `skill`,
the skill it exercises, as `capture-eval` writes it.

### Arms and skill sources (NORMATIVE)

- Skills are injected with Harbor's `--skill` from the repository's working tree
  (`skills/<name>`, or the same path in another worktree for `skill@<ref>`),
  never from the installed copies in `~/.agents/skills/` or `~/.claude/skills/`.
- Every job configuration takes the agent as a setting.
  The default is `opencode`; `claude-code` must work too.
- The model is a setting with no default value in the repository.
- The agent version is pinned in each job configuration.

### Trigger cases

- Hand-written, one directory per request,
  each a valid Harbor task (`harbor lint` passes).
- The instruction is the request as a user would type it.
  It does not mention skills.
- The environment is a small fixture repository
  with enough in it for the request to make sense
  (a failing test for a bug report, a spec file for "is this spec ready").
- The first set covers:
  one request per model-invocable skill,
  taken from `routing-requests.md` and updated for renamed skills;
  at least three requests where no skill applies;
  at least two requests in the territory of a user-invoked skill
  (`disable-model-invocation: true`), where nothing should load;
  and, for at least two skills, a paraphrase of the same request.
- Trigger cases run under the `catalog` arm,
  and under `none` for the null baseline.
- The verifier shares the agent's container
  (`environment_mode = "shared"`),
  because a separate verifier container receives only declared artifacts, not `/logs/agent`.
  `harbor lint` runs with `--ignore shared-verifier`.
- Harbor copies only `tests/` to the verifier,
  and neither copies a symlink out of the task nor resolves one inside it.
  So `tests/skill_loads.py`, `tests/test.sh` and `tests/task.toml`
  are copies of `lib/skill_loads.py`, `lib/trigger_test.sh` and the task's `task.toml`,
  and `scripts/check-evals` fails when a copy differs (`--sync` refreshes them).
- The agent timeout is 120 s.
  Trigger cases grade only the load, not the work the request asks for.
  In the run of 2026-12-12 every load came within 16 s
  and by the agent's sixth step,
  so 120 s is about seven times the slowest load seen.
  A skill loaded only after 120 s counts as a miss, not as late.

### Trigger grading (NORMATIVE)

- `tests/test.sh` reads the agent's transcript through `lib/skill_loads.py`,
  which returns the skills loaded, in order,
  and for each whether it loaded before the agent's first file edit.
- Only skills in this repository's `skills/` count.
  A load of any other skill, such as a harness's built-in skills,
  is recorded as `other_loads` in `skill_loads.json`
  and changes neither the reward nor `false_loads`.
- Reward is 1 when every skill in `expect` loaded
  and no skill in `forbid` loaded;
  when `expect` is empty, reward is 1 only when no skill of this repository loaded.
  Otherwise reward is 0.
- `reward.json` holds numbers only, as Harbor requires:
  `reward`,
  `late` (the number of expected skills that loaded only after the first edit),
  and `false_loads` (the number of loaded skills that are not in `expect`).
- `/logs/verifier/skill_loads.json` holds the lists:
  `loaded`, `late`, `false_loads` and `other_loads`, with `expect` and `forbid`.
- A skill load is the harness's skill tool call:
  opencode's `skill` tool,
  Claude Code's `Skill` tool.
  Reading a `SKILL.md` with a file tool is not a load.
- When the transcript is missing, empty of agent turns, or cannot be parsed,
  the verifier exits with an error and writes no reward.
  It never writes 0 for an unreadable transcript.

### Effect cases

- Written by `capture-eval`, unchanged:
  its done check (lint, oracle 1, nop 0,
  failure on constant and random output) applies.
- Run under `none`, `skill` and `control`,
  each with at least 3 attempts.
- For skills about the user (a gate, a reply shape),
  pass rate cannot see the effect;
  their cases are a follow-up (see below).

### Reports

- `scripts/eval-report` reads Harbor job output for one or more arms
  and prints, per case and arm:
  reward mean and spread over attempts,
  tokens, tool calls,
  and the number of trials that ended in an exception.
- NORMATIVE. A trial enters the reward mean only when the verifier wrote a reward.
  A trial Harbor graded after an exception, such as an agent timeout,
  counts with its reward, and its exception is still shown.
  Trials without a reward are counted apart and never as 0.
- For trigger runs it also prints each case's `loaded`, `late` and `false_loads`.
- A run worth keeping is summarised in `docs/evaluations/<date>/`,
  as the audits there are,
  with the job configuration, agent, model and agent version.

### Failure path

| What fails | What happens | State left |
|---|---|---|
| Image build, rate limit, agent crash | Harbor records an exception for the trial; `--max-retries` may retry it | Trial counted as an exception, not a reward |
| Transcript missing or unparseable | Verifier errors, no reward | Same as above; the report shows it |
| Harness changes its transcript format | Parser fails loudly on the fixtures or in runs | Agent version stays pinned until the parser is updated |
| Agent asks a question and stops | Loads up to that point decide | Normal reward |
| Agent runs long on a trigger case | Agent timeout ends it; Harbor still grades, so the loads so far decide | Reward counts; the timeout shows as the trial's exception |
| Credentials missing | Harbor's credential check fails before the run | Nothing run |

Credentials come only from the host environment,
never from files in `evals/`.

### Verification

1. **Spike**, before writing more than one trigger case:
   run one trigger case under `opencode`, then `claude-code`,
   and observe which of `trajectory.json`, `opencode.txt`
   and the Claude Code jsonl exist when the verifier runs.
   (Done 2026-12-12: `trajectory.json` exists under both,
   so `skill_loads.py` reads only it, and a missing one is an error.)
2. **Unit tests** for `skill_loads.py`,
   on recorded transcripts from both harnesses:
   a hit, a miss, a late load, a `SKILL.md` read by a file tool,
   an empty session, and a malformed file.
   The last two must raise, not return an empty list.
3. **Null baseline**:
   the trigger set under `none` scores 0 on every case with a non-empty `expect`.
4. **Every task** passes `harbor lint`.

## Open questions

- **Which control skill per case.**
  Pick one of about the same length from another domain,
  and record it in `evals/jobs/controls.toml`
  when the skill's first effect case is added.

## Changes during building

Recorded as the spec asks, each with its reason.

- **`reward.json` holds counts, the lists moved to `skill_loads.json`** (Trigger grading).
  Harbor rejects a `reward.json` with any value that is not a finite number
  (`harbor/verifier/verifier.py`, `_parse_reward_json`),
  and treats the key `reward` as the main reward.
- **No raw-log parsers.**
  The spike settled the first open question:
  `trajectory.json` exists when the verifier runs, under both harnesses.
- **The grader and the task's metadata travel as copies** in each trigger case,
  checked by `scripts/check-evals`.
  `harbor lint` rejects a symlink out of the task (`invalid-task-files`),
  and a symlink inside the task (`tests/task.toml` to `../task.toml`)
  was not resolved in the container: the first run failed with no reward,
  as the failure path requires (job `trigger-catalog-opencode-20261212-013329`).
- **Shared verifier, with `harbor lint --ignore shared-verifier`.**
  The spec asked every task to pass `harbor lint`;
  its default rules flag a shared verifier,
  and only a shared verifier can read the trajectory.
- **Job configurations are built by `scripts/run-evals`, not kept as YAML files.**
  Harbor applies one skill list to every task in a job,
  and takes one `--skill` per skill directory,
  so the `catalog` arm has to list every skill in `skills/`,
  and `skill` and `control` depend on which skill a case exercises.
  Static files would drift with every new skill.
  `evals/jobs/agents.toml` pins the agents
  and `evals/jobs/controls.toml` holds the controls;
  `run-evals` writes each run's configuration to `evals/.jobs/configs/`.
- **Only this repository's skills count** (Trigger grading), decided 2026-12-12.
  Both harnesses offer built-in skills next to the injected ones:
  Claude Code's `debug`, `verify` and others,
  and opencode's `customize-opencode`,
  which opencode loaded on `skill-design-terraform` with no skills injected
  (job `trigger-none-opencode-20261212-062037`).
  Each trigger case carries `tests/repo_skills.txt`,
  which `scripts/check-evals --sync` writes from `skills/`
  and `scripts/check-evals` checks.
- **Graded trials count even after an exception** (Reports), decided 2026-12-12.
  Harbor grades after an agent timeout.
  Both `orchestrate-subagents-build` trials timed out at 300 s
  after loading `orchestrate` within 6 s, and scored 1,
  but the report left them out under the earlier rule
  (jobs `trigger-catalog-opencode-20261212-060300`, `trigger-catalog-claude-code-20261212-063601`).
  Only a trial without a reward is counted apart.
- **Trigger agent timeout cut from 300 s to 120 s**, decided 2026-12-12,
  since trigger cases grade only the load.
- **`skill@<ref>` takes a worktree path** (`--from`),
  not a git ref, since Harbor injects skills from directories.
- **Requests from `routing-requests.md` are not held back.**
  They shaped the description rewrites of the 2026-12-07 audit.
  Only the paraphrases written for this set are held back.
- **opencode runs at 2.x, through an agent class in `evals/lib/opencode_v2.py`**
  (Arms and skill sources), decided 2026-12-12.
  Harbor 0.25 installs opencode from the npm package `opencode-ai`,
  whose newest version is 1.19.6:
  2.x is released only on GitHub.
  2.x also moved `--model` under `run`
  and renamed `--dangerously-skip-permissions` to `--auto`,
  so the built-in agent cannot run it.
  The class installs the pinned release binary, checked against its `SHA256SUMS`,
  and keeps Harbor's transcript conversion, since 2.x kept the event format.
  `evals/jobs/agents.toml` names it with `import_path`.
  2.x's `skill` tool takes `id` instead of `name`;
  the grader reads `id` only,
  since evals run on opencode 2.x only, decided 2026-12-12
  (job `trigger-catalog-opencode-20261212-140609`).

## Follow-ups

- Effect cases for skills about the user,
  using Harbor's simulated user
  so that "the agent stops and asks" can be graded.
- Generating trigger cases from a table,
  once the hand-written set is large enough for the duplication to hurt.
- Rerunning effect cases without the skill when the models in use change,
  to find skills ready to retire.
- Recording in `capture-eval/DESIGN.md`
  that checking whether a skill loads now lives in this repository's `evals/`.
