# software-factory

A software factory for a project of many repositories:
an orchestrator you talk to,
workers that build,
and you,
coordinating through a shared board of tasks
and an agent memory.
This README is for you;
`SKILL.md` is for the agent.

## What you get

```
~/acme-project/
  AGENTS.md                     lets your own sessions in the repositories find the memory
  repo1/ ... repo30/            your checkouts, never edited by agents
  .factory-work/task-17/        worktrees for one task, removed when it lands
  factory/
    board/                      tasks, the agent memory (notes/), journal
    orchestrator/               start a session here to steer
    design/                     start a session here to work out how something gets built
    human-review/               start a session here for the reviews that need you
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
   names the agent memory in the project folder's `AGENTS.md`,
   and gives the workers the build and test commands your repositories need.
3. Start a session in `factory/orchestrator/`.
   On a new factory,
   the orchestrator first sets up the agent memory with you:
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
| `cd factory/design && claude` | Design: go through the code with an agent and settle how something gets built; it records the design and proposes the tasks |
| `cd factory/human-review && claude` | Review: the high-risk changes, walked through with you before you sign off or send them back |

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
   High risk waits for you in `human-review/`,
   where the assistant walks you through the PRs
   and records your sign-off or your reasons to send it back.
4. You merge the PRs.
   The sweep notices,
   marks the task done,
   and removes the worktrees.

When a worker is unsure,
it asks a question as a task for the orchestrator or for you,
and its own task waits until the question is answered.
A question about what to build goes to the orchestrator,
one about how to build it to `design/`.
`bin/factory status` lists everything waiting for you,
by the folder to open.

## Design before building

For a feature or refactoring that needs thought about how it is built,
agree on the what with the orchestrator,
then start a session in `factory/design/`.
There you go through the code with the agent,
decide the model, interfaces, and steps,
and it writes the design as a decision note in the agent memory.
It proposes one draft task per step,
each linking the design;
the orchestrator readies them.
Workers follow the design,
reviewers check against it,
and a worker who finds that it does not fit the code
asks back in `design/`.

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
  how many sign-offs each risk level needs and which role gives them,
  whether the factory merges on its own (`AUTO_MERGE`),
  whether the supervisor runs the orchestrator too (`SLOTS_ORCHESTRATOR`),
  so requests get decided while you are away,
  and which role brings its questions to you (`ESCALATION_ROLE`).
- `hooks/`:
  which changes count as high risk (`classify-risk`),
  when a task has landed (`is-landed`),
  how a workspace is set up (`workspace`),
  how PRs are merged (`merge`).
  `hooks/README.md` has the contract.
- A new role, such as a dedicated reviewer:
  a new folder with an `AGENTS.md`.
  Ask an agent in `factory/` to add one.
