# The engineering skill

The `engineering` skill holds my philosophy for software engineering
and the practices that follow from it.
It is large,
and most of it is irrelevant to any single task.
Its structure exists so that an agent reads the few parts
that apply and skips the rest.

## References and playbooks

The skill has two kinds of content.

- **References** (`references/`)
  say what good looks like:
  a principle or best practice on one topic,
  such as type design, testing behavior,
  or not breaking production.
  References also define the shape of the documents that hand work over,
  such as a spec or a PR description,
  so that several playbooks can share one definition.
- **Playbooks** (`playbooks/`)
  say what to do:
  a workflow or a responsibility,
  such as designing a feature, implementing a spec,
  or opening a PR.
  A playbook names the situation it applies in,
  who decides what, the steps to take,
  and the references to read at each step.

An agent routes to a playbook first,
and the playbook routes to references.
The playbook knows the context,
so it can pull in the right principles at the right step,
which an index of principles alone cannot.
Before playbooks existed, `SKILL.md` indexed references directly,
and each reference had to describe its own trigger
well enough for the agent to find it.

The idea is borrowed from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack),
whose `poteto-mode` skill routes a task
to one of its playbooks.
The playbooks here differ in posture:
pstack aims for full autonomy,
while these keep the user in the loop
for design decisions
and keep the agent inside the assigned scope.

## Anatomy of a playbook

Each playbook is one file in `playbooks/` with:

- **Applies when.** The situation,
  stated as what the user asks for or what the agent finds.
  This is what the index in `SKILL.md` repeats.
- **Who decides.** Where the user is in the loop:
  which decisions wait for them,
  and what the agent settles alone.
- **Steps.** Ordered,
  each with the references it pulls in.
  A step names its reference at the point it applies,
  not in a list at the top.
- **Done.** The end state that must hold,
  as conditions an agent can check against
  what the first step set out to show;
  the exits that are not success,
  such as blocked or a "no",
  and what the reply says for each;
  what the final reply holds;
  and which playbook usually comes next.
  Without a checkable end state an agent
  cannot tell when it has finished,
  and a reply that only describes the work hides whether it succeeded.
  The reply is where I review the work,
  so each playbook says what it contains
  rather than leaving it to the agent.

An agent says in the chat,
as it goes,
which steps it follows and which it skips
(see Tracing the work below).
An earlier version had the agent copy the steps into its todo list;
no session did,
so the rule is gone.

## Routing

`SKILL.md` loads on its own
for any non-trivial engineering work,
so no one has to invoke it.
It lists the playbooks first,
then how they hand over to each other
and how to pick one when several seem to fit.
Below them it keeps the index of references,
as a fallback for work no playbook covers.

Rules that apply to every task,
such as restating the goal in the first message,
live in `SKILL.md` under "Start of a task"
instead of being repeated as the first step of each playbook.
The first message also names the playbook the agent picked,
so a wrong route shows up
before any work starts rather than later as wrong behavior.
The steps every code-changing playbook shares
(branch, test first, commit per step, update `CONTEXT.md`, open a PR) live there too,
under "Changing code".

## Tenets

`SKILL.md` opens with "What I care about":
five one-line tenets,
each naming the reference that holds the detail.
They first came about because agents read the playbook and stopped there.
In the first week of playbooks,
six sessions opened a playbook
and none opened a reference its steps named,
so the principles never reached the work.
Fifteen tenets carried every principle into every session,
but most of them repeated what a playbook step already named,
and the list grew too long to weigh.

Now the tenets hold only the principles
that apply at any moment of any task,
which no single step can carry:
think in the model first,
ship the smallest change,
never make the same mistake twice,
don't break production,
and scale the rigor.
The other principles reach the work through the steps that name them,
and the trace makes it visible when they do not.
Tenets are referred to by name, not number,
so that a trace line stays readable when the list changes.

## Tracing the work

I want to follow what an agent does,
while I watch or later in the transcript,
and to see where the skill did not fit.
So the agent says in the chat, as it goes,
in one line each and in a fixed wording:

- each playbook step that names references,
  with the references it read;
- each step it skips, with the reason;
- each tenet or rule it sets aside, with the reason,
  including a codebase convention, rigor scaled down,
  or my own instruction.

A step without references needs no line,
which keeps the chat readable.
A missing line is itself a signal:
a transcript with no step lines
shows a playbook that was not followed.
The fixed wording makes the lines easy to find,
for me and for `reflect-on-engineering` and `session-insights`,
which take them as evidence about the skill.
The final reply repeats the trace only for delegated work,
where it may be the only thing I read.

## Friction

The references say what good looks like,
but an agent in the middle of a task
does not notice that it is violating one.
It notices what it is doing:
writing a patch, copying a transformation,
editing a tenth file for a one-line change.
`references/friction.md` lists design signals in that form,
each pointing to the reference with the cure.

What to do about friction
applies to every code-changing playbook,
so it lives in `SKILL.md` under "When code resists"
rather than in a reference an agent might not open:
fix it in the task
only when the task's change needs it,
otherwise raise it in the follow-up tracker,
or in the reply when there is none.
It is not a separate skill
because it only arises during engineering work,
when this skill is already loaded.
Survey a codebase is the same signals sought on purpose.

## Design stays with the user

I stay in the loop for design.
An agent does not come up with a design
and implement it without my agreement.
There are two ways the design reaches me:

- **In the conversation.** For a change whose design fits in a few lines,
  Build a feature proposes it,
  waits for my choice on each open decision,
  and builds it in the same session.
  No spec, no written plan.
- **As a spec.**
  For a larger design,
  Design ends, optionally,
  in a spec that records it;
  Build a feature starts from such a spec.
  The spec is the hand-off,
  and it is where I review.

Design is the process and a spec is its optional artifact:
the document that records the agreed design and the decisions behind it.
A spec holds the background,
the reasoning, the alternatives considered, and the design.
Parts marked `NORMATIVE`
must be built exactly as written;
the rest is guidance the implementer
may adapt and must report.
Its shape is defined in `references/spec.md`,
so the playbook that writes a spec
and the one that reads it share one definition.

There is no implementation plan between the spec and the build.
Current models are strong enough to choose their own steps from a spec,
and slicing it into a fixed plan first takes that judgment away.
`plan-from-a-spec.md` was removed for this reason;
its one rule that is not about planning, slicing steps vertically,
moved to `references/optimize-for-shipping.md`.
A spec too large for one agent goes through Orchestrate,
which splits the build into slices for subagents.

## Delegated work

The playbooks assume I am there to answer:
"Who decides" names the decisions that wait for me.
Sometimes I hand a task over instead
and want it handled without me,
and then every one of those waits stalls the work.
Saying "I delegate this to you"
switches the agent into delegated work,
a section in `SKILL.md`
that changes how every playbook treats a decision of mine:

- The agent settles questions from what it can read or retrieve
  before it treats one as mine.
- A decision the material does not settle,
  inside the scope and easy to undo,
  the agent makes as I most likely would,
  and records as an assumption.
- Scope, broad changes,
  behavior others rely on,
  and outward-facing actions such as pushing
  stay mine unless I delegate them by name.
  Delegation hands over judgment,
  not authority.

Trust comes from the record, not from being asked.
The reply lists every decision the agent made in my place
with its evidence and the alternative it beat,
so I can review them after the fact
and reverse the ones I disagree with.
It is a section in `SKILL.md`
rather than a playbook,
because it changes how any playbook runs,
not which steps it has.

## Playbooks

The list of playbooks, with when each applies,
is the index in `SKILL.md`.
Three of them take a different posture from the rest:

- **Investigate** is read-only and autonomous:
  the agent settles every fact itself
  and comes back with an answer,
  which may be "no".
- **Survey a codebase**
  is read-only and autonomous too,
  but goes looking for work rather than answering a question:
  it pushes on the code the way real work would and returns
  ranked friction findings for me to pick from.
- **Prototype**
  suspends the production rules and the design gate:
  the agent decides how to build
  and the user reacts to results.

**Orchestrate**
replaces the `agent-software-factory`
and `working-as-an-agent-team` skills.
It is frozen until a real session has used it.

## Moving workflows out of references

Workflow references become playbooks,
so `references/` holds only principles and document shapes.

- `ship-changes/` became Opening a PR,
  with the description guidance and template kept as a reference.
- `find-the-root-cause.md` became the Find the cause playbook for investigations.
  The reference stays for its principles,
  fix a defect
  where the bad state is first created
  and eliminate competing causes one by one,
  which also apply when debugging inside other work.
- `code-review.md` became the Review code playbook.
  The reference keeps the principles:
  calibrating scrutiny,
  naming as a blocker,
  changed tests, weakened verification,
  and classifying findings.
  The output template moved to `review-output.md`, a document shape.
- `find-the-root-cause.md` is listed under principles in `SKILL.md`,
  and the "Workflows" group of references is gone.
  `test-driven-design.md` was merged into `test-behavior.md`.
