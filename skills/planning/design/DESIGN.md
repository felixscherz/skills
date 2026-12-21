# Design: design

## The idea

I want to stay in the loop at the level of intent,
primitives, naming, and key trade-offs —
not co-author specs line by line
or triage dozens of low-level edge cases.
The agent owns the design and its spec:
it investigates the code,
runs throwaway spikes when a run can settle a fork,
runs fresh review passes and fixes minor issues itself,
and communicates with me through concise Markdown briefs
so I can critique, steer, and veto without reading full specs.

A spec is the hand-off artifact for builders,
often an agent without the conversation behind it.
`critique-spec` challenges a spec against its problem
(run automatically by the design owner before briefing me
for non-trivial specs, or standalone by me),
and `phases` splits a spec into usable phases
checked with `goldfish`.

## What it leaves out

- **Pairing mode.**
  Removed on 2026-12-21 to keep one clear ownership model.
  When I want to brainstorm interactively,
  I can just talk through the problem before asking for a design.
- **An implementation plan or task slicing.**
  A spec says what to build and why,
  not in which steps,
  and how only where that must hold.
  Cutting a spec into usable phases lives in `phases`;
  the `tasks` skill was retired on 2026-12-21 to simplify planning.
- **Readiness to build.**
  A spec may leave questions open
  and still be valid for what it covers.
  Whether a phase is ready to build
  is checked one phase at a time via `goldfish`.
- **Prototypes as a separate skill.**
  Throwaway spikes/prototypes are used inside design
  to settle empirical forks instead of asking me;
  a standalone prototype suspends the design gate.
- **How to design well.**
  Domain modelling and module design are craft.

## Decisions

- **Agent owns the design and spec; I critique via briefs** (2026-12-21).
  Reverses the 2026-12-18 "Design is done together by default" decision.
  In practice, pairing and routing every spec edit and review finding
  through me made me the bottleneck:
  - In Claude Code session `8ec1309f` (2026-12-18, docket ADE spec),
    I answered 30+ decision rounds across 6 `goldfish` passes,
    many of them low-level edge cases where I only replied "agree",
    and lost track of the whole ("OK what are we building right now?").
  - In Claude Code session `ffa813f5` (2026-12-21, docket projects spec),
    I had to ask for a custom HTML review page just to review revision 4,
    and after accepting revision 5 the builder still halted with 20 points
    (16 obvious code-alignment fixes + 4 edge-case failure paths)
    for me to approve as revision 6.
  Inspired by Lauren Tan's `pstack` ("You own the design decision",
  synthesis notes, prototypes for empirical forks, caller-first sketches)
  and Matt Pocock's `domain-modeling` (canonical vocabulary).
- **Primitives and naming are always a human gate** (2026-12-21).
  Because I do not read full specs,
  the primitives and their names are my mental map of the system.
  Any addition, rename, merge, or removal of a primitive
  comes to me in the brief,
  and accepted changes update the repository's existing overview/glossary doc.
- **Raise the escalation bar on failure paths and spec edits** (2026-12-21).
  Previously, "what a user or caller sees on failure... are mine to decide"
  and "a spec changes only with my approval" caused agents to escalate
  every crash-mid-command corner case and every wording/code-alignment fix
  (seen in `8ec1309f` and `ffa813f5`).
  Now only the *primary* user-visible failure experience escalates;
  secondary failure paths and non-design spec alignment fixes
  are decided/recorded by the owner or builder and reported for veto.
- **Brief-first Markdown communication, richer when warranted** (2026-12-21).
  Every design presentation uses a structured Markdown brief
  (what changed, model & names, usage sketch, breaking impact,
  decisions for me, notable choices made, review summary, spec path).
  Complex specs or frontend/UI changes may use diagrams or wireframe sketches
  in Markdown rather than forcing me to read the spec or ask for HTML.
- **Automatic fresh `critique-spec` pass before the first spec brief** (2026-12-21).
  The design owner runs up to 2 fresh `critique-spec` passes,
  resolves self-fixable findings autonomously,
  and escalates only real calls in the brief.
  Capped at 2 passes to avoid review spirals like the 6 passes in `8ec1309f`.
- **Design is the process; the spec is its optional artifact.**
  A design that fits in a few lines
  is agreed from a short brief and built without a spec file.
- **`NORMATIVE` marks what must be built exactly as written.**
  Everything else is guidance the builder adapts and reports.
- **An accepted spec may have open questions** (2026-12-18).
  Readiness is checked per phase,
  and building is scoped to the phase asked for.
- **Taken out of `engineering`**
  as the design playbook, the spec reference,
  and building from a spec, in one skill (`ee5da58`),
  so writing a spec and building from one
  share one definition of it.
