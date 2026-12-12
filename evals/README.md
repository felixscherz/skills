# evals

Runnable [Harbor](https://harborframework.com) tasks for the skills in `skills/`.
They answer two questions:

- **Trigger cases** (`tasks/trigger/`):
  does a skill load when it should, and only then?
- **Effect cases** (`tasks/effect/<skill>/`):
  does a task go better with the skill than without it?

The reports written from these runs go in `docs/evaluations/<date>/`.
The design and its decisions are in `docs/specs/skill-evals.md`.

This repository is public:
`evals/` holds public cases only.
Private cases live in a separate private repository with the same layout,
added to a run with `--tasks <that repo>/evals/tasks`.

## Run

Needs Docker and the `harbor` CLI (`uv tool install harbor`).
Credentials come from the environment, as Harbor reads them for the model's provider,
such as `DEEPSEEK_API_KEY` for `deepseek/...`.
The model has no default: pass it with `--model`.

```sh
# trigger cases with every skill, on the default agent (opencode)
scripts/run-evals trigger --model deepseek/deepseek-flash

# the null baseline: no skills, so every case that expects one must score 0
scripts/run-evals trigger --arm none --model deepseek/deepseek-flash

# effect cases of one skill: without it, with it, and with its control
scripts/run-evals effect bug --arm none    --model <model>
scripts/run-evals effect bug --arm skill   --model <model>
scripts/run-evals effect bug --arm control --model <model>

# only some cases, for example to recheck a miss
scripts/run-evals trigger --model deepseek/deepseek-flash --only bug-ci-only-failure

# a revision of the skill from another worktree
scripts/run-evals effect bug --arm skill --from .worktrees/bug-rewrite --model <model>

# compare
scripts/eval-report evals/.jobs/<job> [evals/.jobs/<job> ...]
```

`--agent claude-code` runs Claude Code instead.
For a non-Anthropic model behind an Anthropic-compatible endpoint,
set `ANTHROPIC_BASE_URL` and `ANTHROPIC_API_KEY`
and pass the model as `anthropic/<model>`.
Arguments after `--` go to `harbor run`.
Job output goes to `evals/.jobs/`, which git ignores.

Runs cost money and vary from run to run.
Nothing requires one before a change is integrated.
One trial is not a result: effect cases run 3 attempts by default (`-k`).

## Arms

An arm is which skills a run gets.
`run-evals` builds the job configuration for it;
a task never names an arm.

| Arm | Skills | For |
|---|---|---|
| `catalog` | every skill in `skills/` | trigger cases |
| `none` | none | effect cases; the null baseline for trigger cases |
| `skill` | the case's skill, from this tree or `--from` | effect cases |
| `control` | the skill's control from `jobs/controls.toml` | effect cases |

Skills always come from the working tree, never from the installed copies.
Agents and their pinned versions are in `jobs/agents.toml`.
Changing a version is a deliberate commit,
since a new version can change the transcript the grader reads.
opencode runs at 2.x through `lib/opencode_v2.py`,
which installs the GitHub release binary:
Harbor's built-in opencode agent installs from npm, which stops at 1.x,
and cannot run 2.x's changed CLI.

## Task metadata

Every `task.toml` has under `[metadata]`:

- `kind`: `"trigger"` or `"effect"`, matching its folder.
- `held_back`: `true` when no skill was written or revised from this case.
  Only held-back cases decide whether a revision is kept.

A trigger case also has `expect` and `forbid`, lists of skill names,
and `source`, where the request came from.
An effect case has `skill`, as `capture-eval` writes it.

## Trigger cases

Each is a hand-written task directory.
The instruction is the request as a user would type it, without naming a skill.
The environment is a small fixture repository the request makes sense in.

`tests/test.sh` runs `tests/skill_loads.py`,
which reads the agent's ATIF trajectory at `/logs/agent/trajectory.json`
and counts each call of the harness's skill tool
(opencode `skill`, with `id` in 2.x and `name` in 1.x; Claude Code `Skill`) as a load.
Reading a `SKILL.md` with a file tool is not a load.

- Only skills in `skills/` count, as listed in `tests/repo_skills.txt`.
  Loads of a harness's built-in skills are recorded as `other_loads`
  and do not change the reward.
- Reward is 1 when every skill in `expect` loaded and none in `forbid`;
  with an empty `expect`, only when no skill of this repository loaded.
- `reward.json` holds `reward`, plus `late` (expected skills loaded only after the first file edit)
  and `false_loads` (loaded skills not in `expect`), as counts.
  The lists, with `other_loads`, are in `/logs/verifier/skill_loads.json`.
- An unreadable or missing trajectory writes no reward,
  so Harbor records an exception, never a 0.
- The agent timeout is 120 s: a trigger case grades the load, not the work.
  Harbor still grades a trial that times out,
  so the loads up to then decide.
  `eval-report` counts it with its reward and shows the timeout as its exception;
  only trials without a reward are counted apart.

Harbor copies only a task's `tests/` to the verifier
and does not follow symlinks out of the task,
so `tests/skill_loads.py`, `tests/test.sh` and `tests/task.toml`
are copies of `lib/skill_loads.py`, `lib/trigger_test.sh` and the task's own `task.toml`,
and `tests/repo_skills.txt` lists the skills in `skills/`.
Run `scripts/check-evals --sync` after adding, renaming or removing a skill.
The verifier shares the agent's container,
because only there can it read the trajectory.

### Add a trigger case

1. Copy a case with a similar fixture,
   such as `tasks/trigger/review-branch/` (the `ledger` fixture)
   or `tasks/trigger/bug-ci-only-failure/`.
2. Write `instruction.md`, and in `task.toml`
   the task name, `expect`, `forbid`, `held_back` and `source`.
3. `scripts/check-evals --sync --lint`.

## Effect cases

Written by the `capture-eval` skill into `tasks/effect/<skill>/<slug>/`,
with its done check:
`harbor lint`, the oracle scores 1, the null agent 0,
and the tests fail on constant and random output.
Add the skill's control to `jobs/controls.toml`
before running the `control` arm.

## Check

```sh
scripts/check-evals            # metadata, skill names, and the copies in each trigger case
scripts/check-evals --sync     # refresh the copies first
scripts/check-evals --lint     # also harbor lint (--ignore shared-verifier)
python3 -m unittest discover -s evals/lib   # the grader
```

The pre-commit hook runs `scripts/check-evals` and the grader's tests
when `evals/` or a skill changes,
so a renamed skill breaks the cases that name it.
