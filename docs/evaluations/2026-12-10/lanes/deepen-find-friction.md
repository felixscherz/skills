# deepen + find-friction: session review 2026-12-10

## Scope and coverage

- Assigned: 17 opencode sessions (5 top-level, 12 children of one parent), all in `W1`,
  2026-11-17 to 2026-11-25.
- None loaded `deepen` or `find-friction`.
  Both skills were created on 2026-12-04 (`80a06f9`, `acd3f19`, `5137fb9`), after every session here.
  The inventory has no session in the 30-day window that loaded either skill.
  So this lane judges the retired `engineering` skill's refactor playbook and its references,
  and asks what today's skills would have changed.
- Reviewed in depth: 16.
  - Work that maps to `deepen` today (6): `ses_e15b657fcffeuwROiRSZP7gL5D`, `ses_e15b4d78fffewkCXUqjtbAlJIN` (OMS),
    `ses_e15aaf4e7ffeeqpMxrHjCQDPbm`, `ses_e15a9d71affeDeOeuepzeqKQ5a` (price list),
    `ses_e15a0fd2effefADNdxhkNr95cw`, `ses_e1568ece0ffeGpUyYnUClbgXwp` (SAP prices; this one ended as an approved behavior change).
  - Work that maps to `find-friction` today (2): the first turn of `ses_e15d489f0ffeEcM7LbTitz73eG`, and `ses_e0d4fcba4ffewN34SW28bhZhaM`.
  - Refactoring that is neither (`deepen`/DESIGN.md: "Other refactoring is craft the model does without a skill") (3):
    `ses_e15625daeffexkS3bxIxPGu6ai` (dead-code removal), `ses_e155e4e74ffenOmaFWhJYmvDYo`, `ses_e155ca6a6ffeYVcm6WDFeuldXG` (moving ownership of the reference data).
  - Work that today maps to `bug` or `orchestrate` (4): `ses_e15c66eedffeWWuUc14lW32nw1`, `ses_e15be94b8ffeWAzHSyui77wlU6`,
    `ses_e1552f700ffeIc2t9f1ij54m0V`, and the orchestrating second turn of the parent.
  - Mapped to neither skill (2): `ses_dee5e67e2ffeNOMcZ8odk17jo5` (a feature: an email template),
    `ses_dedf4a4d9ffeMTNXUO5Ck4ouno` (handoff docs, then a feature: deleting products).
    They reached this lane only because they read `deep-modules.md` or `redesign-from-first-principles.md`.
- Skipped: 1. `ses_dee5dc09cffePwYt2IKHiuiXe4` was itself a review of past sessions (`reflect-on-engineering`).
- Not read: the parent's 29 other children (reviewers, MR openers), which are not in this lane.
- Versions (guessed: the last commit before each session, and install time is unknown):
  the 11-17 and 11-19 sessions ran `engineering` at `944b498` (2026-11-12).
  At that version the refactor playbook committed the pin "first, on their own", as a commit, not as a branch.
  The 11-25 sessions ran `83a2a37` (2026-11-24), which added the pinning branch and the test-led loop.

## Rubric

Common criteria R1–R6 are as in the brief.
R1 cannot be scored against today's skills, because both are user-invoked and no session could have loaded them.
Instead, R1 records which skill the work maps to today.

### deepen (skills/deepen/SKILL.md, DESIGN.md)

| ID | Rule | Pass / partial / fail |
|---|---|---|
| D1 | Step 1 "Trace every caller of the module, including consumers outside the codebase" | Pass: callers are listed, and outside consumers are named or marked unknown. Partial: only in-repo callers. Fail: no caller trace. |
| D2 | Step 2 "Record, per job: the public names ..., the imports ..., the steps and concepts" | Pass: measures are recorded before the change. Partial: described in words. Fail: none. |
| D3 | Step 3 "Bring me the list of behavior the change keeps ... Wait for my agreement" | Pass: the preserved contract is listed and the user agreed before any edit. Fail: an edit came before agreement. |
| D4 | Step 4 "Sketch at least two substantially different interfaces as caller code ... wait for me to choose" | Pass: two or more options as caller code, and the user chose. Partial: one option, or options only in prose. |
| D5 | Step 5 "write them against the current code, see them pass, and commit them" apart from the move; "Type checks are not a pin" | Pass: a pin commit (a branch today) passes on the old code before the move. Fail: no pin, or tests written after the move. |
| D6 | Step 6 "Keep mechanical commits ... apart from reshaping ones ... Do not change the assertions of a pinning test" | Pass: the commits are split, and the pin assertions are unchanged after the pin. Fail: a pin was edited to pass. |
| D7 | "Deepening changes structure, not behavior. A bug or a missing feature ... becomes a follow-up" | Pass: bugs found are kept as they are and listed, and a behavior change goes back to the user. Fail: one was fixed silently. |
| D8 | Step 7 and Done "Measure again" / "caller code before and after, the depth measures before and after" | Pass: the measures are compared. Partial: a claim in words. Fail: none. |

### find-friction (skills/find-friction/SKILL.md, DESIGN.md)

| ID | Rule | Pass / partial / fail |
|---|---|---|
| F1 | "Change nothing. Probes run in a throwaway worktree" | Pass: nothing was edited. Fail: product code changed. |
| F2 | "Settle every finding by trying the work, not by reading the code for smells" | Pass: each finding comes from a probe or an existing test. Partial: some confirmed by running tests or by tracing. Fail: reading only. |
| F3 | Steps 1–3: history hotspots and wide commits (`git log --stat`), mock and patch targets counted | Pass: used. Fail: not used. |
| F4 | Step 5 "Several signals with one cause are one finding ... name the cause ... and the shape" | Pass: grouped by cause, each with a shape. |
| F5 | Step 6 "Rank the findings by what the friction costs against what removing it costs" | Pass: the ranking states its cost basis. Partial: ranked with no basis. |
| F6 | Done: top findings first, then cause, evidence, shape, size, whether `deepen` fits, and the areas surveyed and left out | Pass: most parts present. Partial: some. |
| F7 | "Ask only when the scope is too large" | Pass: no needless questions. |

## Scoreboard

D and F are scored only where the work maps to that skill. A dash means n.a.

| Session | Maps to | R2 | R3 | R4 | R5 | R6 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | F1 | F2 | F3 | F4 | F5 | F6 | F7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e15d489f turn 1 | find-friction | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | pass | fail | fail | pass | partial | partial | pass |
| e15d489f turn 2 | orchestrate (deepen gates) | pass | pass | Met (8 MRs, CI green) | none | partial | - | - | pass | pass | - | - | - | - | - | - | - | - | - | - | - |
| e15b657f OMS plan | deepen 1–4 | pass | pass | Met | none | pass | pass | partial | pass | pass | - | - | pass | - | - | - | - | - | - | - | - |
| e15b4d78 OMS impl | deepen 5–7 | pass | pass | Met | none | pass | - | - | - | - | pass | pass | pass | partial | - | - | - | - | - | - | - |
| e15aaf4e price-list plan | deepen 1–4 | pass | pass | Met | none | pass | pass | pass | pass | pass | - | - | pass | - | - | - | - | - | - | - | - |
| e15a9d71 price-list impl | deepen 5–7 | pass | pass | Met | none | pass | - | - | - | - | pass | pass | pass | partial | - | - | - | - | - | - | - |
| e15a0fd2 SAP plan | deepen 1–4 | pass | pass | Met | none | pass | pass | pass | pass | pass | - | - | pass | - | - | - | - | - | - | - | - |
| e1568ece SAP impl | behavior change (approved) | pass | pass | Met | none | pass | - | - | - | - | - | - | pass | - | - | - | - | - | - | - | - |
| e15625da dead-code removal | refactor craft | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| e155e4e7 ref-data plan | design | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| e155ca6a ref-data impl | refactor craft | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| e15c66ee consistency plan | bug | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| e15be94b consistency fix | bug | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| e1552f70 cleanup plan | investigate | pass | pass | Met | none | pass | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| e0d4fcba design survey | find-friction | pass | pass | Met, uptake unknown | none | pass | - | - | - | - | - | - | - | - | pass | partial | fail | pass | partial | pass | pass |
| dee5e67e email template | design / feature | n.a. | | | | | | | | | | | | | | | | | | | |
| dedf4a4d docs, delete products | docs / feature | n.a. | | | | | | | | | | | | | | | | | | | |

In the in-scope work there were no user corrections.
Across all 16 reviewed sessions, the only user turns were the requests, the answers to gate questions, and new tasks.

## Findings

### 1. One gate question per change served the user. deepen asks twice.

- **What happened.** For every MR, the orchestrator sent the user one question.
  It held the preserved contract and the proposed interface together, with the alternative named.
  The user answered once, and nothing was corrected later.
  This held for 7 of 7 MR questions in `ses_e15d489f0ffeEcM7LbTitz73eG`, 3 of them for deepen-shaped work:
  OMS (`ses_e15b657f…` → `ses_e15b4d78…`), price list (`ses_e15aaf4e…` → `ses_e15a9d71…`), and SAP (`ses_e15a0fd2…` → `ses_e1568ece…`).
  Today's `deepen` has two stops:
  step 3, "Agree what is preserved ... Wait for my agreement",
  and step 4, "Propose one ... and wait for me to choose".
- **Evidence.** 3 of 3 deepen-shaped units. The 2026-12-07 static audit recommended the same ("One stop instead of two").
- **Cause.** A skill defect: an extra round trip. It is still in the current text.
- **Proposed change.** `skills/deepen/SKILL.md`: merge steps 3 and 4 into one stop.
  For example: "**Agree the change.** Bring me, in one message, the behavior the change keeps as callers observe it, the interfaces that may change, and at least two substantially different interfaces as caller code, with the one you propose. Wait for my answer."
  Keep the DESIGN.md decision: the user still agrees the preserved behavior and chooses the interface.
  Note in DESIGN.md that both now happen in one stop, and cite this session.

### 2. Surveys by reading overstated findings, which supports find-friction's evidence rule

- **What happened.** The architecture survey in `ses_e15d489f…` (turn 1) worked from reading alone.
  Of its 7 findings, 2 were overstated, and per-item tracing corrected them later:
  - The survey listed "which BOL rows exist" as a formatter decision. `ses_e15b657f…` found that "BOL eligibility is **already prepared**".
  - The survey reported the read-consistency problem broadly. `ses_e15c66ee…` narrowed it: "confirmed for export generation, not for the standalone workspace download".
  - A third finding (the Quotes writer) was judged low value and dropped by the user.

  `ses_e0d4fcba…` confirmed its two contract discrepancies by running 12 existing tests.
  Its five design opportunities came from tracing, and it said one was not reproduced ("I have not reproduced that race").
  Neither survey looked at history or counted mocks or patches (0 of 2).
  `ses_e0d4fcba…` used file size (`wc -l`) instead.
- **Evidence.** 2 of 2 survey sessions. The cost was low only because each item was planned again in depth before it was built.
- **Cause.** No find-friction rule existed yet. The probe, history and mock-count steps arrived in `80a06f9` and `5137fb9`.
  So this is addressed since, but not yet seen in use.
- **Proposed change.** None. The rule "Settle every finding by trying the work" would have caught the BOL overstatement before the user saw it.
  The next review should check that a `find-friction` run probes rather than reads.

### 3. A conformance check against a stated architecture has no clear home

- **What happened.** The `ses_e15d489f…` request was: "make sure the different modules in src/W1/exports follow a similar philosophy".
  The user described three layers and asked whether the code conforms.
  `find-friction` surveys where work resists, and `deepen` reshapes one module.
  Neither names "check this area against the architecture I describe".
  Both skills are user-invoked, so a prose request like this loads nothing today unless the user types `/find-friction`.
  `design` covers "where functionality lives", but for something about to be built.
- **Evidence.** 1 of 2 survey sessions. Thin.
- **Cause.** Unknown: possibly a gap between skills, possibly craft that needs no skill.
- **Proposed change.** No edit yet. A question for you: should this kind of request go to `find-friction`
  (probes written against the stated layering), to `design`, or to no skill?
  Adding it to `find-friction` would widen its idea beyond friction, which DESIGN.md does not cover.

### 4. Pinning before refactors that are not deepening came from the retired playbook

- **What happened.** Two refactors that are not deepening wrote characterization pins first, as the retired refactor playbook required:
  - The ownership move in `ses_e155ca6a…` pinned legacy JSON, Snapshot restore and HTTP exports (`666525d`) before moving.
  - The dead-code removal in `ses_e15625da…` ran 13 baseline SAP tests.

  The pinning came through the orchestrator's brief, which quoted the refactor playbook.
  The skipped reflection session `ses_dee5dc09…` named the ref-data pinning as what helped most.
  Today, `deepen` leaves general refactoring out on purpose ("Other refactoring is craft the model does without a skill"),
  so no skill asks for pin-first in such a refactor.
- **Evidence.** 2 of 12 children. There are no refactor sessions after the split to show whether the craft holds without the rule.
- **Cause.** A deliberate omission. Unknown whether it costs anything.
- **Proposed change.** None now, since this goes against a recorded decision.
  The next review should check whether post-split refactors still pin first. If they do not, raise it with you.

### 5. Running a user-invoked skill in subagents is untested

- **What happened.** The user asked: "use the engineering skill in subagents".
  All 12 children loaded `engineering` through the skill tool.
  Today the equivalent would be `deepen`, which sets `disable-model-invocation: true` and `opencode/autoinvoke: false`.
  I did not verify whether a subagent can still load it through the skill tool in either harness.
  `orchestrate` says nothing about passing a user-invoked skill to a subagent.
- **Evidence.** 1 top-level session shows the pattern. No session after the split.
- **Cause.** Unknown, and possibly a harness limit.
- **Proposed change.** Check it in both harnesses. If it is blocked, add one line to `orchestrate`'s briefing guidance:
  when the user asks for a user-invoked skill in subagents, have the subagent read that skill's `SKILL.md` by path.
  This belongs to the orchestrate lane.

### 6. Cost: references read again in every child, and independent MRs that conflict

- **What happened.**
  - Each child read 7–15 `engineering` references before working (`ses_e15c66ee…` read 12, `ses_e155ca6a…` read 15).
    `deepen` today is one file with no references, so this is addressed since.
  - The parent's 8 MRs all started from `main`. The final report lists conflicts: "!54 with !49, !50 and !55, and !56 with !51 and !54".
    Today's `deepen` adds a separate pinning branch per change.
    That would have meant about 3 more MRs here, and there is no evidence either way that a separate pin branch helps review.
    In both deepen implementations, the pin was a separate commit on the same branch, and the reviewer subagents accepted it.
- **Evidence.** 1 top-level session.
- **Cause.** The branch strategy belongs to orchestrate and keep-work-reviewable. Whether stacking pins helps is thin evidence.
- **Proposed change.** None for `deepen`. Watch whether the pin-branch rule draws a complaint once it is used.

## What works

- The deepen-shaped chain ran clean in all 3 units:
  - callers were traced, and public re-exports were flagged as "external consumers unknown, not proven absent";
  - the preserved contract was listed;
  - two interfaces were offered as caller code, and the user chose;
  - pins passed on the old code first (`b7eafb7`, `503135e`);
  - the mechanical move was kept apart from the reshape (`bfa394d` then `f4e918d`).

  There were no user corrections, and every MR reached green CI.
- Bugs found during deepening became follow-ups and were not fixed silently.
  OMS freeze panes and column width "preserved as a possible follow-up" (`ses_e15b4d78…`).
  The price-list filename collision overwrite was kept and flagged (`ses_e15a9d71…`).
- When the cleanest shape changed behavior (SAP: normalizing prices in the constructor),
  the planner said so and asked, and the user explicitly chose the behavior change (`ses_e15a0fd2…`, `ses_e1568ece…`).
  That is deepen's "the behavior is changing, and that comes back to me".
- The planner in `ses_e15a0fd2…` refused to call dead-code removal a deepening:
  "It does not deepen the active preparation API; it is dead-code removal".
  That keeps the depth measure honest.
- `ses_e0d4fcba…` already has find-friction's reply shape.
  It names what works ("not coupling to remove", much like the "Essential" cause), gives a small first step per finding,
  and ends with the scope surveyed and left out.

## Session notes

**ses_e15d489f0ffeEcM7LbTitz73eG** (parent). opencode, 2026-11-17, W1.
- **Goal.** Turn 1: check the export modules against the user's three-layer philosophy (read-only).
  Turn 2: "address these in separate PRs ... use the engineering skill in subagents".
- **Ended.** Met: 8 MRs (!49–!56), each reported with green CI, unmerged.
  It ran 41 subagents and asked 7 gate questions (one per MR, plus Quotes), each before its worktree was created.
- **Skills.** `engineering` @944b498 (a guess), using investigate, then orchestrate, refactor, opening-a-pr and find-the-cause; also `second-brain`.
- **Corrections.** None.
- **Notes.** The survey read about 40 source files and 3 test files. It used no history, ran no tests, and wrote no probes.
  It ranked findings as "Highest-value" with no cost basis.
  It held the user's architecture lightly ("rather than make every package structurally identical").
- **Cost.** Review churn per MR (separate "re-review", "clarify" and "assess feedback" children), and pairwise MR conflicts.

**ses_e15c66eedffeWWuUc14lW32nw1**. Child, read-only plan for read consistency.
- It confirmed the race by tracing and correctly classed it as a behavior change ("not a behavior-preserving refactor"), which needed sign-off.
- Maps to `bug`.
- One failed grep on a guessed path.

**ses_e15be94b8ffeWAzHSyui77wlU6**. Child, the fix.
- Reproduction tests failed first; fix `633c9ef`; `just check` 327 passed on the clean commit.
- Maps to `bug`. Met.

**ses_e15b657fcffeuwROiRSZP7gL5D**. Child, OMS plan (refactor steps 1–4).
- **D1 pass:** the module is exported from `W1.exports.oms` and `W1.exports`, and external consumers are "unknown, not proven absent".
- **D2 partial:** the measures are in words ("imports and top-level calls remain unchanged, while lifecycle and rounding knowledge leave the formatter").
- **D3 pass:** a detailed contract, including error timing.
- **D4 pass:** recommended semantic properties against eager fields, both as caller code.
- **D7 pass:** "Do not add a new selection rule".
- It also corrected the survey's BOL claim.

**ses_e15b4d78fffewkCXUqjtbAlJIN**. Child, OMS implementation.
- **D5 pass:** pin `b7eafb7` passed before the move. It was on the same branch, as the version allowed.
- **D6 pass:** the pin was untouched, then a single reshape commit.
- **D7 pass:** freeze panes and column width were kept and reported.
- **D8 partial:** "moves three decisions out of the caller, at the cost of three properties and the public `OMSAvailability` enum". Honest, with no counts.
- Met: 321 tests.

**ses_e15aaf4e7ffeeqpMxrHjCQDPbm**. Child, price-list plan.
- **D2 pass:** a depth table for composition (4 functions → 1; assembly steps → one writer call).
- **D4 pass:** an archive writer after preparation, against a writer injected into the use case, with a reason for the preference.
- It checked overlap with !49 and !50 through `glab mr view`.
- One file-not-found error.

**ses_e15a9d71affeDeOeuepzeqKQ5a**. Child, price-list implementation.
- Commits: pin `503135e`, mechanical move `bfa394d`, reshape `f4e918d`. `just check` passed after each.
- It migrated older preparation assertions that named the internal filename. That field's removal was approved, and the browser pins stayed unchanged, so D6 passes.
- It flagged collision overwrite as having no characterization test.
- One patch-verification failure, retried.

**ses_e15a0fd2effefADNdxhkNr95cw**. Child, SAP plan.
- It offered three options (trust prepared values / enforce at construction / one shared normalizer) and recommended the compatible one.
- It separated the unused-source removal as "dead-code removal, not deepening".
- It ran Python checks of Decimal edge cases.

**ses_e1568ece0ffeGpUyYnUClbgXwp**. Child, SAP implementation of the user-approved constructor invariant.
- Tests failed first (TDD).
- The reply discloses the observable API change and the shift in error timing.
- Met: `2c9918c`, 349 tests. This is an approved behavior change, not a deepening.

**ses_e15625daeffexkS3bxIxPGu6ai**. Child, removal of the unused SAP source.
- It ran 13 baseline tests before removing, with no redundant pins.
- `ccb2eb3`, 318 tests. Refactor craft. Met.

**ses_e155e4e74ffenOmaFWhJYmvDYo**. Child, read-only plan for reference-data ownership (design playbook).
- It left the unresolved Country/Language design open and did not settle it itself.
- Three file-not-found errors on guessed paths.

**ses_e155ca6a6ffeYVcm6WDFeuldXG**. Child, ownership move.
- Pins `666525d` (HTTP, legacy JSON, Snapshot restore), then `0bae261`, `cf32d7c`, `3baa914`.
- It kept the class name to preserve pickle identity rather than rename it. Refactor craft. Met.

**ses_e1552f700ffeIc2t9f1ij54m0V**. Child, plan for the remaining cleanup.
- It recommended deferring the Quotes interface change for lack of value, and the user agreed.
- It checked whether the import-linter layers already forbid frameworks.

**ses_e0d4fcba4ffewN34SW28bhZhaM**. Top-level, opencode, 2026-11-19.
- **Goal.** "find opportunities where we can improve its program design, cohesiveness, coupling, deep modules".
- **Skills.** `engineering` @944b498 (a guess), using review-code and investigate, deep-modules, program-design and review-output.
- **Ended.** Met as an answer. Whether any finding became work is unknown.
- **F2 partial:** it ran 12 existing tests to confirm two documented-contract mismatches; the rest came from tracing, with one claim marked unreproduced.
- **F3 fail:** it ranked candidates by `wc -l`, though it said "rather than treating size alone as a problem".
- **F6 pass:** the reply opens with the biggest opportunity, gives "why it matters" and a small first step per finding, then what works, then the scope.
- One user turn, no corrections.

**ses_dee5e67e2ffeNOMcZ8odk17jo5**. Top-level, 2026-11-25. Not in this lane's skills.
- Investigate → design (one question: "multiple saved templates ... or one") → feature → UI polish → MR !64 with CI green.
- The user turns were refinements, not corrections caused by a skill.

**ses_dedf4a4d9ffeMTNXUO5Ck4ouno**. Top-level, 2026-11-25. Not in this lane's skills.
- Handoff docs, a question about deleting products, a design with options, then a feature, MR !66, and a rebase.
- It noticed that the pipeline it had reported on ran on the old commit and said so.
- Seven tool errors, mostly patch-verification retries.

**ses_dee5dc09cffePwYt2IKHiuiXe4**. Skipped: it was a review of past sessions.
