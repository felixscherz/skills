---
name: design
description: Use when the user wants to design a feature, solve a problem before building, or work out a change that does not fit the current model - settling primitives, naming, goals, non-goals, scope, and success criteria - and when writing, updating, or building from a spec. The agent owns the design and spec and communicates with the user through concise Markdown briefs. Not for prototypes or changes that follow a pattern the codebase already uses, not for a whole project's vision (vision), not for critiquing an existing spec on its own (critique-spec), and not for splitting a spec into phases (phases).
metadata:
  depends-on: critique-spec
---

# Design

You own the design and its spec.
I give you the problem, constraints, requirements,
and any ideas I have;
you work out the design,
maintain the spec,
and communicate with me through briefs
so I can critique, steer, and keep an overview
without reading full specifications.

## Who decides

- **I decide**:
  - the problem, goals, non-goals, scope, and what success looks like;
  - **the primitives and their names** —
    introducing, renaming, merging, or dropping a concept,
    or changing how concepts relate,
    always comes to me,
    because the primitives are my mental map of the system;
  - broad or hard-to-reverse changes,
    such as a new framework,
    a new architectural pattern,
    or a change to behavior others rely on;
  - the **primary** user-visible failure experience —
    what a user or caller sees when a core operation fails
    and what may be lost or retried;
  - whether I accept the design.
- **You decide** everything else inside the design's scope:
  secondary failure paths and crash corner cases,
  internal mechanics,
  data shapes that do not change the primitives,
  and wording or code-alignment details.
  Pick the sensible option,
  write it into the design,
  and list notable choices in the brief
  so I can veto or redirect any of them
  without being blocked on them first.
- **Settle facts and empirical forks yourself.**
  Read the code,
  inspect prior art,
  or run a throwaway spike or prototype outside the product source
  whenever an experiment can settle a question
  (a protocol behavior, a timing, an interaction, a layout).
  Ask me only what no read or run can settle.
- Challenge fuzzy or overloaded terms immediately:
  when two things share a word,
  or a term conflicts with the repository's existing vocabulary,
  surface it and propose a crisp canonical name.
- No product code is written while designing.

## Working out the design

1. Read the repository's vision, domain terms, and relevant code first.
   Ask clarifying questions up front only when the problem,
   constraints, or scope are genuinely open
   in a way the repository cannot settle.
2. Settle the model before the details:
   - **The problem**: who has it, what exists today, why it matters.
   - **The primitives**: the concepts, their canonical names, and how they relate.
   - **Goals, non-goals, and scope**.
   - **Success**: observable outcomes that prove the problem is solved.
   - **Revisit when**: situations during building or use
     that mean the design is wrong and must come back here.
   - **The solution**: key decisions with reasons and main alternatives rejected,
     and the failure path designed alongside the happy path.
   A design may leave questions open
   and still be valid for what it covers:
   name each open question and what it holds up.
3. For a non-trivial design,
   write the `Draft` spec
   and run a fresh pass with the `critique-spec` skill against it
   **before** bringing me the brief.
   - You own the critique's findings:
     fix ambiguities, internal contradictions, nits,
     and gaps settled by my constraints or the code yourself.
   - Escalate to me in the brief only findings
     that cross into what I decide
     (problem framing, goals/non-goals, scope, primitives/naming,
     or real product trade-offs).
   - Cap the internal critique-fix loop at **two fresh passes**,
     and stop early once no fundamental or major finding remains.
   For a small design that fits in a few lines,
   skip the spec and critique and bring me the brief directly.
4. Present the **Design Brief** and wait for my feedback.
   When I push back or change something,
   rework what depends on it,
   update the spec,
   and reply with a brief that leads with what changed.

## The Design Brief

Never ask me to read the full spec to give feedback or accept a design.
Every design proposal, revision, and post-review update
is presented as a concise Markdown brief
that I can decide from on its own:

1. **What changed** *(on follow-up rounds)*:
   two to four lines on how the model or decisions moved since the last brief,
   so I never lose track across revisions.
2. **The model & names**:
   the primitives, one line each,
   how they relate,
   and what is **new, renamed, or removed**.
3. **How you use it**:
   a short concrete sketch of the surface —
   a few CLI commands, a user flow, or a UI layout sketch —
   so I can judge the model from how it feels to use.
4. **What it changes or breaks**:
   migration impact or existing behavior affected (omit if none).
5. **Decisions waiting on you**:
   numbered, riskiest first,
   each with the options and your recommendation.
   Keep this to real calls that need my judgment,
   not low-level edge cases.
6. **Notable choices you made**:
   choice + main alternative rejected,
   so I can veto anything I disagree with
   without reading the spec.
7. **Review summary** *(when review passes ran)*:
   a few lines on what fresh reviewers caught and you already fixed.
8. **Spec**:
   the path to the full spec if I want to zoom in.

For complex specs or frontend/UI changes,
make the Markdown brief richer where it helps understanding:
include Mermaid or ASCII diagrams
(state transitions, entity relationships, flows)
or wireframe sketches,
and write it as a standalone Markdown file if it grows long.

## The spec

The spec is the builder's hand-off artifact,
owned and maintained by you,
so someone without this conversation can build from it
and later see why it looks the way it does.
It says what to build and why,
not in which steps,
and how only where that must hold.

- Put it where the project keeps design documents,
  or else in `docs/specs/<slug>.md`,
  committed with the project.
- Start with a title, status, and date:
  `Draft` while open,
  `Accepted` once I accept the design from the brief,
  and `Implemented` once everything it asks for has merged.
- Sections, in order,
  dropping one only when it has nothing to say:
  **Background**,
  **Goals and non-goals** (with in/out of scope),
  **Success criteria**,
  **Reasoning**,
  **Alternatives considered**,
  **Design** (starting with the primitives),
  **Revisit when**,
  and **Open questions** (what is open, what it holds up,
  and what a builder does until it is).
- Mark what must be built exactly as written with `NORMATIVE`.
  A heading ending in `(NORMATIVE)` covers its whole section;
  a bullet or paragraph starting with `NORMATIVE.` covers only itself.
  Everything unmarked is guidance the builder may adapt to the code.
  Reserve `NORMATIVE` for external contracts,
  primary failure behavior,
  data formats,
  domain rules,
  and deliberate decisions I made.
  Write each normative statement and success criterion
  so it can be checked by observable behavior or concrete shape.
- **Updating the spec**:
  - While `Draft`, update it freely as you refine the design or resolve review findings.
  - Once `Accepted`, changes that alter goals, non-goals, scope,
    primitives/naming, or `NORMATIVE` contracts need my approval.
    Non-design fixes (code-alignment wording, broken paths,
    obvious edge-case readings that preserve intent)
    may be recorded directly with their reason and reported in the brief.
- **Keep the repository's vocabulary current**:
  when an accepted spec adds, renames, or drops a core primitive,
  update the repository's domain terms or overview document
  (such as `CONTEXT.md`, `AGENTS.md`, or `GLOSSARY.md`,
  following whatever the repository uses)
  so my high-level map of the system stays in one place.

## Building from a spec

You may be asked to build all of a spec,
or only one phase of it.
What you were asked to build is your scope.

- Read the spec in full.
  When its status is not `Accepted`,
  ask me before building from it.
- Before building, check the spec against the code inside your scope:
  - **Stop and bring to me** only ambiguities, gaps, or contradictions
    that change goals, scope, primitives/naming,
    primary user-visible failure behavior,
    or a `NORMATIVE` contract.
  - **Fix and record directly** non-design wording or code-alignment issues
    that have one obvious reading consistent with the spec's intent,
    and decide unmarked parts as adaptations.
    Do not halt the build to ask me to sign off on routine spec alignment.
  - A gap outside your scope is not yours to close:
    name it and go on.
- Build normative parts exactly as written.
  Adapt unmarked parts to the code where that serves the intent,
  and record each adaptation and its reason.
- Give every normative requirement in your scope a check that proves it.
- Set the spec's status to `Implemented`
  in the change that completes the whole spec.

The reply maps each normative requirement in scope to the check that proves it,
lists each adaptation and non-design spec fix with its reason,
lists anything built that the spec does not ask for,
names any situation under **Revisit when** that came up,
and names what remains open.
