# Hooks

The parts of the workflow that depend on this factory's domain.
The engine calls a hook at a fixed point in a task's life.
An executable file here with a hook's name replaces the default
from the `software-factory` skill;
without one, the default runs.

Every hook gets the task folder as `$1`
and these environment variables:
`FACTORY_ROOT`, `REPOS_ROOT`, `WORK_ROOT`,
`TASK_ID`, `TASK_DIR`, `TASK_PRS`, `TASK_REPOS`, `TASK_RISK`.
What a hook prints is appended to the task's `hooks.log`.

| Hook | Called | Arguments | Answer |
| --- | --- | --- | --- |
| `is-landed` | by the sweep, for each task in review with PRs | | exit 0 landed, 1 waiting, 2 changes requested |
| `classify-risk` | on `factory task submit` | `$2` the author's level | a level on the last line of stdout sets a floor |
| `merge` | by the sweep, when `AUTO_MERGE=yes` and the sign-offs are in | | exit 0 merged |
| `workspace` | on `factory workspace` | `$2` source repo, `$3` worktree, `$4` branch | exit 0 created |

The defaults use `gh` and `git worktree`:
a task has landed when all its PRs are merged,
the author's risk level stands,
and a worktree starts from origin's default branch.
