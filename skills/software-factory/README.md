# software-factory

A software factory for a project of many repositories:
an orchestrator you talk to,
workers that build,
and you,
coordinating through a shared board of tasks
and a project memory.
This README is for you;
`SKILL.md` is for the agent.

## What you get

```
~/acme-project/
  .agents/project-memory.json   lets your own sessions in the repositories find the memory
  repo1/ ... repo30/            your checkouts, never edited by agents
  .factory-work/task-17/        worktrees for one task, removed when it lands
  factory/
    board/                      tasks, the project memory (notes/), journal
    orchestrator/               start a session here to steer
    human/                      start a session here to do your part
    worker/                     the supervisor starts workers here
    bin/factory                 the factory command
    factory.env                 configuration
    hooks/                      your overrides of the default hooks
```

The factory folder holds state only.
Code is worked on in `.factory-work/`,
one worktree per repository a task touches,
on the branch `factory/task-<id>`.

## Set it up

1. Install the skill
   (see the repository's README).
2. Start a session in the project's folder
   and tell the agent:
   "Set up a software factory here."
   It creates `factory/`,
   writes the memory config,
   and gives the workers the build and test commands your repositories need.
3. Start a session in `factory/orchestrator/`.
   On a new factory,
   the orchestrator first sets up the project memory with you:
   it drafts the project description from your repositories,
   and asks you for the direction:
   goal, users, non-goals, principles.
   Everything it judges later is judged against that direction.

## Work with it

You work from three places:

| Where | What you do there |
| --- | --- |
| `cd factory/orchestrator && claude` | Steer: say what you want built and discuss it; the orchestrator pushes back, and turns what is ready into tasks |
| `factory/bin/factory supervise`, in its own terminal | Keep it running: it starts workers when there is work |
| `cd factory/human && claude` | Your part: reviews of high-risk changes, decisions, and answers to the workers' questions |

A typical loop:

1. You tell the orchestrator
   "add retries to the billing client in repo1 and use them in repo3".
   It checks the request against the direction and earlier decisions,
   and creates a task once the request states the problem,
   acceptance criteria,
   and scope.
2. A worker claims the task,
   works in worktrees of repo1 and repo3,
   opens one PR per repository,
   and submits the task with a risk level.
3. Low and medium risk is reviewed by workers,
   each sign-off from a fresh run that did not write the change,
   so one worker is enough.
   High risk waits for you in `human/`,
   where the assistant walks you through the PRs
   and records your sign-off or your reasons to send it back.
4. You merge the PRs.
   The sweep notices,
   marks the task done,
   and removes the worktrees.

When a worker is unsure,
it asks a question as a task for the orchestrator or for you,
and its own task waits until the question is answered.
Your questions show up in `human/`.

## Commands you will use

```sh
bin/factory status              # what waits for you, open, held, blocked, in review
bin/factory supervise --once    # first runs: work until nothing is left, then exit
bin/factory pause [--resume]    # stop or restart new worker runs
bin/factory task show <id>      # one task with its status, answers, and reviews
```

Run logs are in `factory/.runtime/runs/`.
To undo what the factory did,
`git revert` its commits in `factory/`;
PRs and pushed branches stay as they are.

## Change how it behaves

- `factory.env`:
  how many workers,
  timeouts,
  how many sign-offs each risk level needs,
  and whether the factory merges on its own (`AUTO_MERGE`).
- `hooks/`:
  which changes count as high risk (`classify-risk`),
  when a task has landed (`is-landed`),
  how a workspace is set up (`workspace`),
  how PRs are merged (`merge`).
  `hooks/README.md` has the contract.
- A new role, such as a dedicated reviewer:
  a new folder with an `AGENTS.md`.
  Ask an agent in `factory/` to add one.
