# First trigger run, 2026-12-12

The first run of the trigger cases in `evals/`
(`docs/specs/skill-evals.md`),
on both harnesses,
with the null baseline.
One trial per case and arm:
these are first readings, not results.

## Setup

| | |
|---|---|
| Cases | the 20 in `evals/tasks/trigger/` at commit `300ca25` |
| Model | DeepSeek-V4.1-Flash (`deepseek-flash`) |
| opencode | 1.19.6, `deepseek/deepseek-flash` |
| Claude Code | 2.1.346, `anthropic/deepseek-flash` through DeepSeek's Anthropic-compatible endpoint |
| Harbor | 0.25.0, Docker, 4 trials at a time |
| Arms | `catalog` (all 26 skills) on both; `none` on opencode |
| Jobs | `trigger-catalog-opencode-20261212-060300`, `trigger-catalog-claude-code-20261212-063601`, `trigger-none-opencode-20261212-062037` |
| Cost | opencode about $0.07 (catalog) and $0.04 (none). Claude Code reports $5.32, but prices the tokens as an Anthropic model; at DeepSeek's prices its 4.2 M tokens cost about as much as opencode's 2.7 M |

The full table, per case and arm, is in `trigger-table.md`,
written by `scripts/eval-report`.

An earlier attempt of the same three jobs, run at the same time,
lost all 60 trials to `AgentSetupTimeoutError`:
12 containers installing Node at once took longer than 360 s.
They are recorded as exceptions, not as zeros, as the spec requires.
The fixtures now carry the agents' system dependencies (`300ca25`),
and the jobs ran one after another.

## Findings

1. **The null baseline holds.**
   With no skills injected,
   every case that expects a skill scored 0 on opencode.
   The grader does not pass a case the agent could not have loaded.

2. **Positive cases** (15: one per model-invocable skill, plus two paraphrases).

   | | hit | miss | no reward |
   |---|---|---|---|
   | opencode | 11 | 3: `bug-ci-only-failure`, `bug-pipeline-paraphrase`, `unslop-release-notes` | 1: `orchestrate-subagents-build` (timeout) |
   | Claude Code | 12 | 1: `delegate-going-to-bed` | 2: `orchestrate-subagents-build` (timeout), `review-branch` (`NetworkConnectionError`) |

   `bug` missing twice on opencode stands out:
   across the four opencode runs of `bug-ci-only-failure` today
   (one in the spike, two while testing `run-evals`, one here),
   it loaded twice,
   once with only `bug` and `review` installed
   and once with the whole catalog.
   More attempts (`-k`) would tell noise from a description problem.

3. **opencode loads user-invoked skills.**
   With the catalog, opencode loaded `cleanup-worktrees` and `deepen`
   on the requests in their territory,
   though both set `opencode/autoinvoke: false`
   (`skills/skill-design/references/harnesses.md`).
   Claude Code honoured `disable-model-invocation` on the same cases.
   Either opencode 1.19.6 ignores the key,
   or it ignores it for skills in `~/.config/opencode/skills/`,
   where Harbor puts them.
   Not checked yet against an `npx skills` install.

4. **opencode has built-in skills too.**
   With no skills injected,
   opencode loaded `customize-opencode` on `skill-design-terraform`.
   The spec's open question about Claude Code's built-in skills
   applies to both harnesses.

5. **Requests where no skill applies passed everywhere**
   (`none-rename-variable`, `none-run-tests`, `none-unit-tests-parser`).

6. **Timed-out trials were graded, and the report drops them.**
   Both `orchestrate-subagents-build` trials hit the 300 s agent timeout
   while the agent built the feature.
   Harbor grades after an agent timeout (its error policy marks `AgentTimeoutError` as graded),
   and both trials scored 1: `orchestrate` loaded first.
   `eval-report` leaves them out of the mean,
   because the spec says a trial with an exception never enters it.
   The spec's own failure-path table says a timeout should be graded on the loads so far.
   That conflict was settled the same day:
   a graded trial counts, with its exception shown
   (see "Second run").

## Not covered

- One trial per case and arm: no spread, no confidence.
- No `none` arm on Claude Code.
- No effect cases yet.

## Second run: 120 s timeout, and opencode 2.x

The same 20 cases, after three changes:
grading counts only this repository's skills (`b8f6924`),
the agent timeout is 120 s and graded trials count even after an exception (`cefdc8f`),
and opencode runs at 2.5.1 from its GitHub release (`a859ea6`).
Harbor's built-in opencode agent installs from npm,
which stops at 1.19.6,
so the first run tested an opencode a major version behind.
Both opencode versions ran,
so the two can be compared.

| | |
|---|---|
| opencode 2.5.1 | `trigger-catalog-opencode-20261212-141619`, `trigger-none-opencode-20261212-142816` |
| opencode 1.19.6 | `trigger-catalog-opencode-20261212-122739`, `trigger-none-opencode-20261212-125622` |
| Claude Code 2.1.346 | `trigger-catalog-claude-code-20261212-133502`, and `trigger-catalog-claude-code-20261212-144010` for the four cases whose install failed there |
| Cost (as reported) | opencode 2.5.1 $0.12 + $0.06, opencode 1.19.6 $0.07 + $0.03; Claude Code $5.46, priced as an Anthropic model as before |

The full table is in `trigger-table-2.md`.

1. **The null baseline holds on both opencode versions.**

2. **Positive cases** (15), with every skill installed:

   | | hit | miss | no reward |
   |---|---|---|---|
   | opencode 2.5.1 | 13 | 2: `bug-pipeline-paraphrase`, `unslop-release-notes` | – |
   | opencode 1.19.6 | 13 | 1: `unslop-release-notes` | 1: `design-multi-tenant-billing` (`NetworkConnectionError`) |
   | Claude Code | 15 | – | – |

   `unslop` missed on every opencode run today (three),
   and loaded on both Claude Code runs:
   the strongest sign so far of a description problem on one harness.
   `bug` loaded on both cases with opencode 1.19.6 this time,
   after missing both in the first run,
   so one trial per case cannot tell its misses from noise.

3. **opencode 2.5.1 did not load the user-invoked skills.**
   With every skill installed,
   it loaded neither `cleanup-worktrees` nor `deepen` on their requests,
   where 1.19.6 loaded both, in both runs.
   One trial each:
   it suggests 2.x honours `opencode/autoinvoke: false`,
   without proving it.

4. **opencode 2.5.1's built-in skill is called `opencode`.**
   It loaded it with no skills injected,
   on `skill-design-terraform` again.
   It is recorded under other loads and does not affect the reward.

5. **Timed-out trials now count.**
   Eight trials hit the 120 s timeout.
   The four with every skill installed
   (`orchestrate-subagents-build` on all three agents, `delegate-going-to-bed` on opencode 1.19.6)
   scored 1, since the skill loaded within the first steps.
   The four without skills scored as the null baseline requires.
   The first four Claude Code cases lost their first trial
   to a failed download of Claude Code during setup,
   four containers at once;
   the rerun scored all four.
   The report counts those as trials without a reward, not as misses.

## Not covered

- Still one trial per case and arm.
- No `none` arm on Claude Code.
- No effect cases yet.
