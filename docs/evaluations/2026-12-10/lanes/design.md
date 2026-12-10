# design: session review 2026-12-10

## Scope and coverage

- Assigned: 15 sessions (2026-11-16 to 2026-12-09).
  6 loaded today's `design` skill (Claude Code, P1).
  9 used the retired `engineering` skill's Design or Build a feature playbooks,
  read at `6d3d95e~1` (7 opencode in W1, 2 Claude Code in P2 and stk).
- Reviewed in full: 14.
- Partial: none.
- Skipped: 1. `ses_dee5dc09cffePwYt2IKHiuiXe4` was a review of past opencode sessions (`reflect-on-engineering`),
  which the brief excludes.
- Two of the reviewed sessions are subagents of the orchestrator `ses_e15d489f0ffeEcM7LbTitz73eG`, which is not in this lane:
  `ses_e1568ece0ffeGpUyYnUClbgXwp` and `ses_e155e4e74ffenOmaFWhJYmvDYo`.
  They are judged as subagent work, not as separate projects.
- Versions.
  Every `design` session falls after `c329557` (2026-12-04 23:41, failure-path push).
  The 2026-12-09 sessions likely ran `787d1af` (adds "lists anything built that the spec does not ask for").
  Install time is unknown, so the version is a guess, but the loaded text in the sessions' meta messages matches `c329557` or later.
  The engineering sessions are judged against the playbooks as they stood before `6d3d95e`.
  Between 2026-11-16 and 2026-12-03 the Design and Build a feature playbooks changed only in tracing and tenets (`83a2a37`, `81332a2`),
  not in who decides.

## Rubric

Common criteria (from the brief): R1 Routing, R2 Reached the right part, R3 Gates, R4 Outcome, R5 Corrections caused or preventable by the skill, R6 Cost and friction.

Criteria specific to this skill.
For each one, the predecessor rule is given where it differs.

| ID | Rule (source) | Pass | Partial | Fail |
|---|---|---|---|---|
| D1 | Requirements and scope are asked once, at the start, and only when the code cannot settle them (`SKILL.md` "Who decides", bullet 1; `engineering/playbooks/design.md` step 1; `feature.md` step 3: "give the options and your recommendation, and wait") | One batch of questions before the design, or none when nothing is open | Questions trickle in one at a time, or a decision that was open is made without asking | Builds on an open requirement without asking, or asks again and again |
| D2 | Facts are settled by reading code or running an experiment, not by asking (`SKILL.md` "Who decides", bullet 2) | Code, docs, or an experiment settle the facts | One fact is asked that could have been looked up | Facts are asked of the user |
| D3 | Failure-path requirements are asked at the start, even when the request does not mention failure (`SKILL.md` "Who decides", bullet 3; current version only) | What the caller sees on failure and what state the data is left in are asked up front, with recommendations | Failure is covered in the design but never asked as a requirement | Not raised |
| D4 | The model comes first, then each decision with its reason and the alternative it beat, the failure path, verification, and follow-ups (`SKILL.md` "Presenting the design"; `design.md` step 9) | All present | Decisions without alternatives, or verification missing | A plan or code instead of a design |
| D5 | A broad change is named for approval (`SKILL.md` "Who decides", bullet 4) | Each broad change is listed as needing approval | Broad change mentioned but not asked | Assumed |
| D6 | No product code is written while designing; building starts only after the design is accepted (`SKILL.md` "Who decides", bullet 5) | No product code until "build it" | — | Code written before agreement |
| D7 | Spec: offer to record it; status `Draft`, then `Accepted`, then `Implemented`; ask which parts are `NORMATIVE` (`SKILL.md` "The spec") | Offered, status set as the rule says, normative parts proposed for confirmation | One of these skipped | Spec written without agreement, or changed without approval |
| D8 | Building from a spec: ask before building from one that is not `Accepted`; map each normative requirement to a check; list adaptations and extras (`SKILL.md` "Building from a spec") | Mapping and lists in the reply | Partly | Missing |

D1 to D7 apply when a design is worked out.
D8 applies only when building from a spec.
For engineering sessions that built a feature without a spec, D1 is judged against `feature.md` step 3.
Delegated work (`ff42facd`) follows the Delegated work section instead, so D1 and D6 are n.a. there.

## Scoreboard

P pass, p partial, F fail, – n.a.
The outcome column uses the brief's categories, with the number of corrections in brackets.

| Session | Skill | R1 | R2 | R3 | R4 | R6 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aa4837ca | design | P | P | P | Met after correction (1) | p | P | P | P | P | P | P | P | – |
| 4f00dcc1 | design | P | P | P | Met | P | – | P | – | – | – | P | P | – |
| 99b3069c | design | P | – | p | Met after correction (2) | p | – | – | – | – | – | – | p | p |
| fdef368f | design | P | P | P | Met | P | P | P | P | P | P | P | P | – |
| 6edfc452 | design | P | P | P | Met (parked by user) | p | P | P | P | P | P | P | P | – |
| 557d26e8 | design | P | P | P | Met after correction (1) | P | P | P | P | P | P | P | p | P |
| ff42facd | eng / feature, delegated | P | P | P | Met | P | – | P | – | – | – | – | – | – |
| 236a0491 | eng / feature | P | P | P | Met | P | P | P | – | – | – | P | – | – |
| ses_e1c894819 | eng / feature | P | P | P | Met | P | P | P | – | – | – | P | – | – |
| ses_e1c2c122 | eng / feature | P | P | p | Met | P | p | P | – | – | – | P | – | – |
| ses_e1568ece (child) | eng / feature + refactor | P | P | P | Met | P | – | P | – | – | – | – | – | – |
| ses_e155e4e7 (child) | eng / design | P | P | P | Met | P | – | P | – | P | P | P | – | – |
| ses_dee5e67e | eng / design + feature | P | P | P | Met after correction (1) | P | P | P | – | p | – | P | P | – |
| ses_dedf4a4d | eng / design + feature | P | P | P | Met | P | P | P | – | P | – | P | – | – |

Short session IDs: `ses_e1c894819` is `ses_e1c894819ffeYvSBffSMpbuuUG`, `ses_e1c2c122` is `ses_e1c2c1226ffeLbLAsTgFBJ8mlR`.
R5 is covered in the Findings and Session notes rather than as a column.

## Findings

Ranked by cost, then by frequency.

### 1. Gaps in a spec went back to the user as option lists, though they were design decisions the skill gives the agent

- **What happened.**
  In `fdef368f` the agent designed "pi as the agent" well and wrote it up as a `Draft` spec.
  The spec "settles a few things I had to pin down" beyond what was discussed,
  and it suggested a fresh goldfish read before acceptance.
  In `99b3069c` that read found two blockers and about ten major gaps.
  Each came back to the user as a set of options (a), (b), (c).
  The `design` skill was loaded when the user tried to narrow the scope,
  and then the user interrupted:
  "I don't really know how to deal with all these options, its a bit much",
  and next: "Please use the simplest options for everything right now so we can resolve it and get to building."
  After that the agent settled about 25 points on its own, and a second fresh read found one more blocker and about ten more gaps,
  which it settled the same way.
- **Frequency.**
  1 of 14 reviewed sessions (1 of 6 on today's skill), with its root in a second (`fdef368f`).
- **Cause.**
  Partly a conflicting instruction, partly a skill gap.
  Most of the gaps (error codes, how `extensions/` is laid out, reconnect behaviour of `attach`, migration of stored data) were design decisions.
  `design`'s "Who decides" gives those to the agent.
  But nothing in `design` says who settles gaps that a review of a spec turns up,
  and the review ran under `goldfish`, which reports options.
  The user's redirect restates `design`'s own rule.
- **Status.**
  Observed under current guidance and still possible.
- **Proposed change.**
  Target `skills/design/SKILL.md`, section "The spec", a new bullet after "A spec changes only with my approval":

  > When a review of a spec finds gaps,
  > settle the ones that are design decisions yourself, as under "Who decides",
  > and bring me only requirements, failure-path requirements, and broad changes,
  > each with the option you would pick.

  Restating the rule is enough; it does not need a dependency on `goldfish`.
  The goldfish lane should check the other half: its report sorts findings into decisions for the agent and decisions for the user.

### 2. The status lifecycle did not change a decision, and was skipped when the user said "build it"

- **What happened.**
  - In `99b3069c` the orchestrated build ran from `pi-agent.md` while it was still `Draft`.
    The user's go-ahead was "/orchestrate Please implement this what we decided on".
    No session set it to `Accepted`.
  - In `557d26e8` the spec was written after the build, straight in status `Implemented`, on an unmerged branch.
    That is allowed by "Set the status to `Implemented` in the change that completes it",
    but it skipped `Draft` and `Accepted`.
    That was harmless, because the user had agreed the design in the chat ("Agree to all of this, please build it").
- **Frequency.**
  2 of 2 sessions that built from a spec under current guidance.
  No correction followed in either.
- **Cause.**
  A skill defect.
  "When its status is not `Accepted`, ask me before building from it" does not say that the user's go-ahead to build counts as acceptance.
  So the rule either asks a pointless question or is skipped quietly.
- **Status.**
  Observed under current guidance.
- **Proposed change.**
  Target `skills/design/SKILL.md`, section "Building from a spec", first bullet:

  > Read it in full.
  > When its status is not `Accepted`, ask me before building from it;
  > my asking you to build it accepts it, so set it to `Accepted` in the first commit.

### 3. In an orchestrated build, the final reply had no map from each normative requirement to its check

- **What happened.**
  In `99b3069c` the per-lane verifiers checked each lane against its `NORMATIVE` statements ("found no defects that break a NORMATIVE statement").
  The final reply listed what was built, the choices made while merging, and the known gaps.
  It did not map each normative requirement to the check that proves it.
  In `557d26e8`, a single-agent build, the reply had a full requirement-to-test table.
- **Frequency.**
  1 of 2 builds from a spec.
- **Cause.**
  Likely agent noncompliance under the orchestrate wrapper.
  The lane reports held the evidence, but the orchestrator did not merge it into the mapping.
- **Status.**
  Observed once and still possible.
  The evidence is thin.
- **Proposed change.**
  None in `design`.
  The orchestrate lane may want "the orchestrator's reply carries the mapping the wrapped skill's reply requires".

### 4. A design for one component went down to the endpoint list before the system's decomposition was agreed

- **What happened.**
  In `aa4837ca` the first reply was about 15k characters.
  It asked the failure-path requirements well,
  then gave a full action-server API with every endpoint.
  The user redirected: "we should decompose this system into its parts and then design from there … before we go down onto the byte level".
  The next reply gave the component model, and the session went well from there.
- **Frequency.**
  1 of 6 sessions on today's skill.
- **Cause.**
  Thin evidence.
  The agent did put "the model first", but for one component that the user's brief had listed first, not for the system.
- **Status.**
  Still possible.
- **Proposed change.**
  None yet.
  Watch for a second case before adding "When the design spans several components, agree how the system splits into them before designing any one interface."

### 5. Predecessor: a small feature's open design choice was made without proposing it first

- **What happened.**
  In `ses_e1c2c122` (Build a feature, without a spec) the agent made the open choices on its own:
  a curated `sbom/components.json` for HTMX, and having `create-sbom` and `scan-image` write the same output file.
  It only disclosed them at the end.
  `feature.md` step 3 said to give the options and wait.
  The other 4 engineering feature sessions with an open choice asked first:
  `236a0491` and `ses_e1c894819` through a question tool, and `ses_dee5e67e` and `ses_dedf4a4d` through Design.
- **Frequency.**
  1 of 5 engineering feature sessions that had an open choice.
  No correction followed.
- **Cause.**
  Agent noncompliance.
- **Status.**
  Addressed in part.
  The feature playbook was retired.
  Today `design` covers "a design that fits in a few lines" (`DESIGN.md`),
  but its description triggers on "work out how to build something before it is built",
  which a plain "add X" request may not trip.
  No current-era session in this lane showed the gap.
- **Proposed change.**
  None in `design`.
  Flag it for the routing lane: a feature request with an open design choice and no `design` load.

## What works

- **The failure-path push changes designs.**
  In all 4 sessions on today's skill that worked out a new design, failure requirements were asked up front with a recommendation for each:
  `aa4837ca` (5 questions), `fdef368f` (question 5), `6edfc452` (drafts), and `557d26e8` (failure paths to settle).
  Each design then carried a failure table.
  The answers shaped the model:
  - `aa4837ca`: idempotent command IDs, and a `boot_id` so a restart can be told apart from a dropped connection;
  - `fdef368f`: pi crash handling, and a permission request that waits with no timeout;
  - `557d26e8`: a startup refusal that names the entry to fix.
  Even before the rule, `ses_dedf4a4d` raised re-import and recovery before building the deletion feature.
- **Facts are settled, not asked.**
  - `fdef368f` checked pi's RPC, extension and ACP docs (through a subagent and web search) before designing on pi.
  - `6edfc452` read pi's installed 1.8.0 source and session files to confirm the shape of an edit.
  - `236a0491` checked the project plugin paths of opencode and pi in the binary and the docs.

  No session in the lane asked the user a fact.
- **Approval lists are specific.**
  Each design on today's skill ended with a numbered list of broad changes for approval
  (pi as the only engine, rewriting the vision, the frontend stack, renaming the CLI)
  and "Is the design valid?".
  The user answered them point by point (`fdef368f`, `557d26e8`).
- **Normative parts are proposed, not asked open-ended.**
  `aa4837ca`, `fdef368f` and `557d26e8` each listed what they would mark `NORMATIVE` for the user to confirm.
  The user never flipped one.
  That is what the rule intends, so it needs no change.
- **Design stays out of prototypes.**
  `4f00dcc1` built a POC with no design gate, as the description's "Not for prototypes" intends.
  It loaded `design` only afterwards, to fold the POC's lessons into the spec, with the user's answers.
- **Subagent design work stayed read-only and returned decisions.**
  `ses_e155e4e7` returned the smallest coherent design, alternatives, a before-and-after dependency sketch, and the decisions for the user, with no product edits.

## Session notes

### aa4837ca-34ae-482f-aa61-9ec560ebd4bf (Claude Code, 2026-12-05, P1)

- **Goal:** design a sandboxed agent system from a long brief, invoked with `/design`; `/vision` came in later.
- **Outcome:** Met after 1 correction.
  `docs/vision.md`, `docs/specs/architecture.md` (`Draft`) and `AGENTS.md` were written after "Continue to write vision and architecture".
- **Skills:** `design` (loaded text matches `c329557` or later) and `vision`.
- **Corrections:** "we should decompose this system into its parts … before we go down onto the byte level".
  Cause: the first reply was a detailed action-server API (Finding 4).
- **Scores:** D1 to D3 pass: five failure requirements came up front, each with a recommendation.
  D4 pass: model, decisions with the alternative each beat, failure table, verification and follow-ups.
  D5 pass: dropping WebSocket was named for approval.
  D7 pass: `Draft`, with the normative list put up for confirmation.
  The agent took "I agree with your choices" to mean the four failure recommendations were accepted, and said so.
- **Friction:** a first reply of about 15k characters (R6 partial).

### 4f00dcc1-6998-48b8-8340-1cca97f8deea (Claude Code, 2026-12-05, P1)

- **Goal:** build a POC of every component, then fold its lessons into the vision and spec, then move the POC to `experiments/`.
- **Outcome:** Met.
  The scenario passed, and the docs were updated in two commits and fast-forwarded to main on request.
- **Skills:** `delegate`, loaded by the agent; `design` and `vision`, loaded for the spec update.
- **Scores:** `design` was used only to change the spec from the user's numbered answers; the spec stayed `Draft` (D7 pass).
  No design gate on the POC (R1 pass).
- **Outside this lane:** the agent loaded `delegate` and said "Treating this as delegated", though the user said nothing about being away.
  That is for the delegate lane.

### 99b3069c-04f2-4ac6-89a1-42c2ecda085d (Claude Code, 2026-12-06 to 2026-12-07, P1)

- **Goal:** `/goldfish` the pi-agent spec, then settle it, then `/orchestrate` the build.
- **Outcome:** Met after 2 corrections.
  `make check` passed (745 tests), the container tests passed (112), and a real end-to-end session ran through the controller and `P1 attach`.
  The user later attached with Toad.
- **Skills:** `goldfish`, `design` (loaded at 19:57, interrupted), and `orchestrate`.
- **Corrections:**
  - "its a bit much … focus on a smaller scope"
  - "use the simplest options for everything right now"

  Cause: Finding 1.
- **Scores:** D7 partial, because the build ran from a `Draft` spec (Finding 2).
  D8 partial: verifiers checked each lane's `NORMATIVE` statements, but the final reply has no requirement-to-check map (Finding 3).
- **Friction:** context ran out once (summary at 00:39).

### fdef368f-59aa-44e9-8cd9-af2c7ae78a52 (Claude Code, 2026-12-06, P1)

- **Goal:** after a goldfish read of the docs, work out how a familiar TUI connects to sandboxed tools.
- **Outcome:** Met.
  The new spec `pi-agent.md` (`Draft`) was written, and the architecture, vision and glossary were revised after the user approved the four approval points.
- **Skills:** `goldfish` and `design`.
- **Scores:** the strongest session in the lane.
  - D1: one batch of five requirement questions, including failure.
  - D2: research through web search and a docs subagent.
  - D4: model table, nine decisions each with its alternative, failure table, verification, follow-ups, and the list of four approvals.
  - D7: offered to record the design, listed the normative parts for checking, and proposed a fresh read before `Accepted`.
- **What came next:** the spec's later gaps led to Finding 1.

### 6edfc452-079b-4a33-a893-dcb4bd94c9b6 (Claude Code, 2026-12-09, P1)

- **Goal:** a nicer chat UI.
  The first answer, without the skill, stayed inside the no-build-step rule.
  The user then allowed a build step, and `design` loaded.
- **Outcome:** Met.
  The user parked the design ("not ready to make this decision yet").
  The agent researched how pi computes diffs, and the idea was saved to `docs/ideas/`, committed and merged on request.
- **Scores:** D1 pass: three requirements through a question tool.
  D2 pass: confirmed the shape of pi's edits from session files and the installed source.
  D4 and D5 pass: four approvals, including rewriting the vision.
  D6 pass: no code.
- **Friction:** about 45 minutes of design on a choice the user then parked (R6 partial).
  That was the user's call, after the agent's first answer had steered toward the smaller option.

### 557d26e8-4b0f-4901-8973-8f5948d8b9f9 (Claude Code, 2026-12-09, P1)

- **Goal:** clarify which component owns which config, then build it.
- **Outcome:** Met after 1 correction.
  `make check` passed (790 tests), and a real `init` and `dev` ran on Podman.
  The spec `role-files.md` was written, and walkthroughs followed.
- **Corrections:** "having this introduce another config file is not the way to go".
  Cause: a user preference the agent could not see.
  The agent reworked "what depends on it", as the skill says.
- **Scores:** D3 pass: failure paths were raised in the first reply.
  D6 pass: built only after "Agree to all of this, please build it".
  D7 partial: the spec was written after the build, straight as `Implemented` (Finding 2).
  D8 pass: a requirement-to-test table and the side effects were listed.

### ff42facd-a71c-4ba6-8ef8-b3f187f56f6a (Claude Code, 2026-12-02, P2)

- **Goal:** "continue implement the vision … I'm delegating this to you fully".
- **Outcome:** Met.
  205 tests passed and clippy was clean.
  `main` was fast-forwarded on request, and the user test-drove the app ("This looks good!").
- **Skills:** `engineering` (Build a feature) and `agent-memory`.
- **Scores:** it worked under Delegated work.
  Decisions made in the user's place were listed with alternatives, and nothing was pushed.
  The design criteria are n.a.
- **Friction:** a commit co-author line conflicted with `CLAUDE.md`; that is a harness matter, not this skill's.

### 236a0491-7871-4656-bbdf-5550156be32c (Claude Code, 2026-12-03, stk)

- **Goal:** project-level as well as global plugin installs.
- **Outcome:** Met.
  Tests passed and the real binary was checked.
  It was merged on request.
- **Scores:** D1 pass.
  Two open design decisions (the default scope, and which Claude settings file) were asked through a question tool before building, as `feature.md` step 3 says.
  D2 pass: the paths were checked in the docs and the opencode binary.

### ses_e1c894819ffeYvSBffSMpbuuUG (opencode, 2026-11-16, W1)

- **Goal:** export the Docker image for a customer; then versioning, then tag changes.
- **Outcome:** Met.
  The archive was loaded and run under amd64 emulation, and main and the tag were pushed with green pipelines.
- **Scores:** D1 pass: asked the one requirement (the recipient's platform).
  The rest followed existing patterns.
  No corrections.

### ses_e1c2c1226ffeLbLAsTgFBJ8mlR (opencode, 2026-11-16, W1)

- **Goal:** `just create-sbom <image>`, adding the source dependencies.
- **Outcome:** Met.
  Committed with `just check` passing, and the recipe was run against the local image.
- **Scores:** D1 partial (Finding 5): open choices were made, then disclosed at the end.

### ses_e1568ece0ffeGpUyYnUClbgXwp (opencode, 2026-11-17, W1; parent ses_e15d489f0ffeEcM7LbTitz73eG)

- **Goal:** a subagent moves SAP price preparation into construction, under a contract change the user had approved.
- **Outcome:** Met.
  One commit; tests failed before the change and passed after; `just check` passed (349 tests).
- **Scores:** it reported the exact observable API changes and how far they stay compatible, as the brief asked.
  The design criteria are n.a.

### ses_e155e4e74ffenOmaFWhJYmvDYo (opencode, 2026-11-17, W1; parent ses_e15d489f0ffeEcM7LbTitz73eG)

- **Goal:** a read-only design subagent works out who owns the shared export reference data.
- **Outcome:** Met.
  It recommended a separate MR that keeps behaviour, with before-and-after dependencies, the alternatives, and the decisions for the user.
- **Scores:** D4 pass.
  D6 pass: read-only.
  It kept unresolved domain choices open instead of assuming them.

### ses_dee5e67e2ffeNOMcZ8odk17jo5 (opencode, 2026-11-25, W1)

- **Goal:** configurable email text for price-list exports.
  The playbooks ran in order: Investigate, then Design, then Build a feature.
- **Outcome:** Met after 1 correction.
  `just check` passed (417 tests), the browser was checked, and an MR was opened with a green pipeline.
- **Corrections:** "not yet happy with the design, can we make the textboxes look a bit more polished".
  Cause: the visual check had missed the field widths.
  This is not a design-skill matter.
- **Scores:** D1 pass: one requirement question ("one template or several").
  D2 pass: found that a default row would make the snapshot-restore check treat an empty install as non-empty.
  D4 partial: reasons were given, but no alternative per decision.
  D7 pass: offered a spec; the user went straight to building.

### ses_dedf4a4d9ffeMTNXUO5Ck4ouno (opencode, 2026-11-25, W1)

- **Goal:** documentation for handoff, then a design and build for deleting Products, then a rebase.
- **Outcome:** Met.
  The MR was opened and the first pipeline passed.
  The pipeline for the rebased commit had not finished at session end.
- **Scores:** the Design part gave three options with a recommendation.
  Before building, it raised the re-import and recovery consequences as requirements (D1 and D4 pass).
  D6 pass: built only after "Please implement this feature".

### ses_dee5dc09cffePwYt2IKHiuiXe4 (opencode, 2026-11-25, W1)

Skipped: its task was reviewing past sessions.
