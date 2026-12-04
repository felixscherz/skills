# Baseline

How well agents work in a repository
comes from real tasks,
not from a feeling.
A baseline replays tasks the team already finished
and records how the agent did,
so a fix can be shown to move the number
and the repository can be placed on the ladder.

## Pick the tasks

- 10 to 20 tasks from merged PRs and closed issues,
  from the last few months.
- A mix that matches the ladder:
  bug fixes for L1,
  features with a clear description for L2,
  maintenance (dependency upgrades, cleanup, a flaky test) for L3.
- Prefer tasks whose PR has tests,
  so success can be checked without judgement.
- Skip tasks that depend on knowledge outside the repository
  that no document holds,
  but note them:
  each is an intent finding.
- Write the task list down with,
  for each, the commit before the change,
  the issue or PR text the agent gets,
  and how to tell success
  (the PR's tests, the behavior it added).

Ask the user to confirm the list before running it.
They know which tasks are representative.

## Run them

For each task:

1. Check out the commit before the change
   in a fresh worktree.
2. Give the agent only what a person would have had:
   the issue text, or the PR description without the diff.
3. Let it work without stepping in.
   Record the transcript.
4. Score it:
   - **Done**: the PR's tests, or equivalent ones, pass,
     and the change does what the PR did.
   - **Interventions**: how many times a human would have had to step in,
     and why.
   - **Review rounds**: how many comments a reviewer would leave,
     judged against the merged PR.
   - **Where it went wrong**: the first point it left the right track,
     and what in the repository would have kept it there.

The last field is the useful one.
Each "what would have kept it there"
is a finding for the report,
on the rung it belongs to.

When running the tasks with a subagent or a separate session,
use the same harness and model the team uses,
and record which, so later runs compare.

## Place the repository on the ladder

The level is the highest one
whose tasks agents finish
with the human role the ladder names,
and the task horizon is the largest task finished
without a human stepping in.
A level needs most of its tasks done,
not one lucky run.
Report the level with the numbers behind it.

## Re-run after fixes

Run the same tasks after a batch of fixes,
with the same harness and model.
Phase 1 is done
when the repository climbs a level on them.
Keep the task list and the results with the report,
so the comparison is like for like.

## What to measure over time

Offer these to the user as numbers worth tracking,
not as part of the first assessment:

- ladder level and task horizon per repository
- review rounds per agent PR
- share of review comments that became checks
- human minutes per merged agent PR
- the committed baselines (warnings, suppressions, flaky tests) over time
