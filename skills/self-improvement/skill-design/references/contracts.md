# Contracts: what a skill assumes, who decides, and when it is done

A skill sets up an agent
to act on its own for a while.
Three things keep that autonomy useful:
knowing what it may assume,
knowing which decisions are its to make,
and knowing when to stop.

## Assumptions, and what to do when they fail

Write the skill for the normal case:
the tools are installed, the files exist,
the binding is in place.
Do not open with a checklist
the agent works through before doing anything;
in the normal case it only costs time.

Instead,
give the skill a short section
for when an assumption turns out not to hold,
and say what the agent does then.
For each dependency that can be missing:

- **What it is** -
  the tool, file, MCP server, or binding.
- **How it shows** - the error, the missing file,
  the script's non-zero exit.
- **What to do** -
  ask the user, fall back to something named,
  proceed without it, or stop.
  `interfaces.md` covers the choice for bindings.

Do not tell the agent to install or upgrade
a missing or wrong dependency on its own:
ask the user first.
A quiet install can make the agent's own check pass
in an environment the real target does not have
(arXiv:2608.11888).

A check script
can help the agent diagnose the failure
once it has happened (see `scripts.md`).

## Who decides

Say which decisions belong to the user
and which belong to the agent. Without this,
an agent either asks about everything
or decides things it should not.

- **The user decides**
  what only they can know or should own:
  which of several valid targets to work on,
  anything involving credentials, cost, accounts, or shared state,
  and trade-offs
  that depend on their priorities.
- **The agent decides**
  everything else in the skill's scope:
  approach, tools, order, file layout, naming.
  Say so explicitly,
  so it does not stop to ask.
- **Ask only what the environment cannot answer.** If the repository, the binding,
  or a command can settle it,
  the agent looks instead of asking.

Every wait has a cost:
the user's attention,
and work stalled until they answer.
Spend it where a miss cannot be undone
(arXiv:2606.08919):

- name what irreversible miss the wait guards against;
- make it conditional where you can,
  such as waiting only when something outward or shared is touched;
- merge waits that come up together into one question;
- and put the riskiest first,
  so it is not lost among routine approvals.

A short "Who decides" section near the top works well.
`create-verification-skill` has one:
the user picks the surface
when several are equally primary and anything needing credentials;
the agent picks the harness, the helpers,
and which features to map first.

## Done

Say when the work is finished
and what the agent hands back. Without it,
the agent stops when it feels finished,
and that point moves from run to run:
sometimes before the result is verified,
sometimes after a round of unrequested polish.

A "Done" section at the end states:

- **The result** - the files, commits,
  or state that exist when it is finished,
  and where.
- **The evidence** -
  the lightest check that proves the result,
  such as the generated skill
  followed end to end once.
  Once it passes, stop verifying;
  rerun only what a later change touched.
  A loop of checks or review rounds
  gets a limit on the number of passes.
  Excessive verification was the largest cause
  of the runs a skill made costlier
  (arXiv:2608.11888).
- **The reply** -
  what the final message names:
  what was done, where it is,
  what stayed unverified,
  what comes next.

When the skill has natural stopping points
before the end,
such as waiting for the user to approve a proposal,
name those too.
