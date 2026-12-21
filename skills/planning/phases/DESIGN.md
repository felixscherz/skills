# Design: phases

## The idea

I want to stay at the level of intent, primitives, and feedback,
and hand implementation to agents
once a spec is specified well enough.
Phases are the bridge.
Each phase delivers a usable vertical slice of the spec
that I can try and learn from,
so the spec is checked against something real
before the next part is built,
and a wrong spec is found after one phase,
not after all of them.

## What it leaves out

- **How to build anything.**
  A phase names which parts of the spec it delivers,
  never how,
  except where the spec marks a part `NORMATIVE`.
  How to build is where I trust the model.
- **Task / PR slicing.**
  The `tasks` skill was retired on 2026-12-21 to simplify planning;
  phases alone are the planning layer below a spec.
- **Implementation readiness.**
  Whether a phase can be built without questions
  is `goldfish`'s reading,
  which this skill runs before a phase is built.

## Decisions

- **Agent owns the phase plan and `goldfish` readiness loop** (2026-12-21).
  Previously, `phases` brought every `goldfish` finding straight to me
  and forbade fixing even minor spec gaps without my approval.
  Now the agent owns the slicing and readiness loop (capped at 2 fresh passes),
  applies unambiguous/code-settled fixes itself,
  and communicates via a concise Phases Brief framed around
  which primitives and behaviors become usable and what each phase tests.
- **Phases go back on `14f3316`, for a different reason**
  (2026-12-18).
  `engineering` dropped its plan-from-a-spec playbook
  because a fixed plan of steps
  takes the model's judgment away.
  Phases are not steps:
  they cut the spec into parts
  that I can try and check one at a time,
  and leave every step to the builder.
  The first real case:
  in Claude Code session `8ec1309f` (2026-12-18, the docket ADE spec),
  the agent proposed "three slices, each usable on its own"
  when asked whether to build,
  judged by how well I could test them.
- **Every phase is usable and a test of the spec.**
  A phase that is only a layer
  teaches nothing about whether the spec is right.
  So each names the success criteria
  and revisit situations it puts to the test,
  and the riskiest go first.
- **Readiness is read per phase** (2026-12-18).
  Reading a whole spec for readiness
  kept a valid spec in review for six rounds
  in the same session,
  because it held parts deliberately left for later.
