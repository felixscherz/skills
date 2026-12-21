# Design: design

## The idea

Design is where I want to spend my time.
Understanding the problem,
finding its primitives,
and deciding what we want and do not want
need my judgment and taste;
implementation I can hand to agents
once the design is specified well enough.
So design stays in the problem space,
and I work through it with the agent as a pair,
not as a reviewer of its proposals.
An agent does not build a design I have not agreed to.

A design can be recorded in a spec,
which is the hand-off to whoever builds it,
often an agent without the conversation behind it.
The spec is the first of three documents:
`phases` splits it into phases,
and `tasks` slices a phase into pull requests.
`critique-spec` reviews a spec against its problem
before any of that.

## What it leaves out

- **An implementation plan.**
  A spec says what to build and why,
  not in which steps,
  and how only where that must hold.
  The split into phases and tasks lives in its own document,
  owned by `phases` and `tasks`.
  That split says which parts are built together,
  not how to build them:
  models choose their own steps well from a spec,
  which is why `engineering` dropped its plan-from-a-spec playbook
  (`14f3316`),
  and that reason still holds for steps.
- **Readiness to build.**
  A spec may leave questions open
  and still be valid for what it covers.
  Whether a part is ready to build
  is checked one phase at a time.
- **Prototypes.**
  A prototype suspends the design gate:
  the agent builds and I react to results.
- **How to design well.**
  Domain modelling and module design are craft.

## Decisions

- **Design is the process; the spec is its optional artifact.**
  A design that fits in a few lines
  is agreed in the conversation and built in it.
- **`NORMATIVE` marks what must be built exactly as written.**
  Everything else is guidance the builder adapts and reports.
  Without the marker,
  a builder treats every line as binding
  or every line as a suggestion.
- **Design is done together by default** (2026-12-18).
  The agent works as another engineer pairing with me:
  we take turns,
  it brings its own ideas and pushes back.
  It designs on its own only when I ask,
  and then we review the result together.
  This replaced "I settle the requirements,
  the agent designs, and I accept it",
  which kept me out of the part of the work
  I most want to do.
- **Facts are never asked.**
  The agent settles what it can observe
  by reading code or running a throwaway experiment.
- **A design settles the problem before the solution**
  (2026-12-18):
  the primitives, goals and non-goals, scope,
  success criteria,
  and the situations that send us back to the design
  (**Revisit when**).
  The spec carries them as sections,
  so a critique can judge the design against the problem,
  and a phase can say which success criteria it tests
  and which revisit triggers it could hit.
- **An accepted spec may have open questions** (2026-12-18).
  Holding a spec to "buildable in full, no questions"
  kept a design in review that was valid for its scope:
  in Claude Code session `8ec1309f` (2026-12-18, the docket ADE spec),
  `goldfish` read the spec six times
  and said "not ready" every time,
  first for parts the spec had deliberately left to later specs,
  then for repository state outside the spec.
  Readiness is now checked per phase,
  and building is scoped to the phase or task asked for.
- **The failure path is designed with the happy path, not after it.**
  I tend to think through the happy path and gloss over the failure path,
  yet that is where design gets hard
  and where a good one holds up over time.
  What a user or caller sees on failure,
  and what state their data is left in,
  are requirements,
  so the agent asks me about them
  even when the request does not mention failure.
  Designed alongside,
  failure handling can reshape the model,
  with a pending state, a compensating action,
  or an operation that is safe to repeat,
  instead of being bolted onto a finished one.
  The skill says what to decide and show,
  not how to handle failure, which is craft.
  It covers only the failures that change the design,
  so the agent does not list every exception.
- **A builder brings me only the gaps that touch what I decide**
  (2026-12-18).
  Building from a spec once asked to settle every ambiguity with me,
  which contradicted the builder's licence
  to adapt unmarked parts and record why.
  Gaps in normative parts, requirements, and failure behavior
  still come to me;
  the rest are adaptations.
- **A broad change is named for my approval**,
  such as a new framework or pattern,
  or a change to behavior others rely on,
  because it reaches beyond the design at hand.
- **Taken out of `engineering`**
  as the design playbook, the spec reference,
  and building from a spec, in one skill (`ee5da58`),
  so writing a spec and building from one
  share one definition of it.
