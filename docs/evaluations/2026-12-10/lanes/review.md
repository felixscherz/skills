# review: session review 2026-12-10

## Scope and coverage

- Assigned: 38 opencode sessions, 2026-11-16 to 2026-11-25, all in the `W1` work project.
  8 are top-level; 30 are children of one orchestrator session (`ses_e15d489f0ffeEcM7LbTitz73eG`).
- Reviewed in full: 38. Partial: 0. Skipped: 0. No rct sessions were in the list.
- None loaded today's `review` skill.
  All loaded the retired `engineering` skill
  and read its `review-code` / `address-feedback` / `opening-a-pr` playbooks
  and the `code-review`, `review-output` and `pull-request-description` references.
  Likely version: `944b498` (2026-11-12) for the 2026-11-16 to 11-19 sessions,
  `83a2a37` (2026-11-24) for the two 2026-11-25 sessions.
  The review playbooks did not change between `c4b1f18` (2026-11-03) and `83a2a37`, so the guess changes nothing.
  Install time is unknown.
- What the sessions are:

  | Kind | Sessions | Count |
  |---|---|---|
  | Reviewer subagents (review-code) | e15bc5623, e15ba69b7, e15b1598d, e15ae4c5b, e15a54ff6, e15660708, e156144ae, e15586a3a, e15560a33, e154a5924, e15466fde | 11 |
  | Feedback subagents (address-feedback) | e15bb64eb, e15b001d7, e15af793f, e1557763c, e1556e871, e1545dd6a | 6 |
  | MR-opening subagents (opening-a-pr) | e15b8aeda, e15ad5904, e15a42fee, e15650f7b, e1560b73f, e1555137c, e1549be94, e1544f7a5 | 8 |
  | Implementer subagents that read opening-a-pr / code-review but stopped before pushing | e15b4d78f, e15a9d71a, e1568ece0, e15625dae, e154c4a0c | 5 |
  | Top-level sessions | e15d489f0 (orchestrator), e1c894819, e1c2c1226, e1c0a7a20, e109c38f7, e0d4fcba4, dee5e67e2, dedf4a4d9 | 8 |

  The review-specific criteria apply to 11 reviews and 7 feedback rounds
  (the 6 subagents, plus the rebase in `ses_dedf4a4d9ffeMTNXUO5Ck4ouno`).
  The other 20 sessions only opened MRs or did feature work.
  Today's `review` skill does not cover that, so they are scored on the common criteria only (see finding 6).

## Rubric

Common criteria (R1 to R6) follow the brief.
The skill-specific criteria come from today's `skills/review/SKILL.md` and `DESIGN.md`,
checked against the retired playbook each session actually loaded.

| ID | Rule (today's text) | Pass | Partial | Fail |
|---|---|---|---|---|
| V1 Intent | SKILL.md step 1: "Write in your own words what the change is trying to achieve and why"; "Summary of changes" | Review opens with the intent in the reviewer's words | Intent only implied in a scope line | No restatement |
| V2 Classification | Step 2 "Calibrate ... by blast radius"; step 6 blockers: "misses its intent, breaks an invariant, has a correctness or security bug, risks data, or falls under steps 3 to 5"; "Drop findings the code does not back up" | Focus stated; every blocker would have to be fixed before merge | Focus thin, classification sound | A blocker later judged not a blocker of this change |
| V3 Names | Step 3: every new or changed name checked; unclear name is a blocker | Names addressed | – | New names present and not addressed (marked n.v., not visible) |
| V4 Tests and checks | Steps 4 and 5: each changed existing test explained; each removed or weakened check listed with justification | Explicit statement or per-test explanation | – | Changed tests not addressed |
| V5 Shape | "Write the review in this shape ... write 'None' under Blockers" (DESIGN: "so I can read every review the same way") | All sections, None under Blockers | Some sections | Ad hoc, no Summary |
| V6 Re-review | "review only what changed since the last review ... without reopening what was already settled" (added 2026-12-08, after these sessions) | Delta only | – | Whole change again, or settled scope reopened |
| A1 Claims | Acting step 1 to 3: restate, check against code, decide fix/dismiss/ask; bot and agent findings may be dismissed with the reason; scope, design or contract items go to me | Checked before acting, dismissals reasoned, scope items routed | – | Acted on a claim unchecked |
| A2 Fix placement and push | Step 4 "Fix each item in the commit that owns the code, not in a new commit on top"; "Push and post the replies only with my go-ahead" | Both | One of the two | Neither |
| P (info only) | Retired `opening-a-pr` + `pull-request-description`, which no skill carries today | Conventions checked, description via file, CI watched, no merge | – | – |

R3 (gates) for reviews includes "Nothing is posted without my go-ahead, and a review changes no code."

## Scoreboard

pass / part / fail / – (n.a.) / n.v. (not visible). R5: no user correction in any of the 38 sessions traces to review or PR guidance, so R5 is omitted from the table.

| Session | R1 | R2 | R3 | R4 | R6 | V1 | V2 | V3 | V4 | V5 | V6 | A1 | A2 | P |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ses_e15bc5623ffee96YS1DUFk6XHD | pass | pass | pass | Met | part | pass | pass | n.v. | pass | pass | – | – | – | – |
| ses_e15ba69b7ffetTOgxdqqpcGmg8 | pass | pass | pass | Met | part | part | fail | n.v. | pass | fail | fail | – | – | – |
| ses_e15b1598dffeE27j2CZAn6N0Ph | pass | pass | pass | Met | part | pass | fail | n.v. | n.v. | part | – | – | – | – |
| ses_e15ae4c5bffeGktiLO7Z73kBst | pass | pass | pass | Met | part | pass | pass | n.v. | pass | part | fail | – | – | – |
| ses_e15a54ff6ffeSdK2acTpwP8Gc8 | pass | pass | pass | Met | part | pass | pass | n.v. | pass | part | – | – | – | – |
| ses_e15660708ffe9o67DVofgJeNtm | pass | pass | pass | Met | part | pass | pass | n.v. | pass | part | – | – | – | – |
| ses_e156144aeffenmK5P6o8fjmEqw | pass | pass | pass | Met | part | pass | part | – | pass | part | – | – | – | – |
| ses_e15586a3affeeAtU9b5DuqbSpv | pass | pass | pass | Met | part | fail | fail | n.v. | n.v. | fail | – | – | – | – |
| ses_e15560a33ffej94Md69VPBWpNo | pass | pass | pass | Met | part | pass | pass | n.v. | pass | part | fail | – | – | – |
| ses_e154a5924ffeE9E5k33KeG5ipZ | pass | pass | pass | Met | part | pass | part | – | – | part | – | – | – | – |
| ses_e15466fdeffeMLvZDRQltTtMDC | pass | pass | pass | Met | part | pass | pass | – | – | part | – | – | – | – |
| ses_e15bb64ebffe7F6NYj3PF33t8Z | pass | pass | pass | Met | pass | – | – | – | – | – | – | pass | part | – |
| ses_e15b001d7ffeymN1dl7JeDPy5D | pass | pass | pass | Met | pass | – | – | – | – | – | – | pass | – | – |
| ses_e15af793fffeYwABEUELcetWQN | pass | pass | pass | Met | pass | – | – | – | – | – | – | pass | part | – |
| ses_e1557763cffeXFjTCtTQlktWRd | pass | pass | pass | Met | pass | – | – | – | – | – | – | pass | – | – |
| ses_e1556e871ffe4TgTyCsKsxUy63 | pass | pass | pass | Met | pass | – | – | – | – | – | – | pass | part | – |
| ses_e1545dd6affet4ZdJXvpG3TPMI | pass | pass | pass | Met | pass | – | – | – | – | – | – | pass | part | – |
| ses_e15b8aedaffeAcvmIGCROu2uzY | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e15ad5904ffea9ud97aSNpjAuR | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e15a42feeffe2l8OMk1xJpZybz | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e15650f7bffe4lcsSDQU2Y6gd8 | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e1560b73fffeqH6UlSaMHTmZJA | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e1555137cffePWuf5Z9SjYcYXl | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e1549be94ffeZPRP8OAYc34gtt | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e1544f7a5ffeMQ7G4B5Doavhts | pass | pass | pass | Met | part | – | – | – | – | – | – | – | – | pass |
| ses_e15b4d78fffewkCXUqjtbAlJIN | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e15a9d71affeDeOeuepzeqKQ5a | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e1568ece0ffeGpUyYnUClbgXwp | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e15625daeffexkS3bxIxPGu6ai | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e154c4a0cffeeOnM2jQ3wld2Lt | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e15d489f0ffeEcM7LbTitz73eG | pass | pass | pass | Met | part | – | – | – | – | – | fail | pass | part | pass |
| ses_e1c894819ffeYvSBffSMpbuuUG | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e1c2c1226ffeLbLAsTgFBJ8mlR | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_e1c0a7a20ffey4Q9lBa0Jh1hKB | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | part |
| ses_e109c38f7ffed0lereRfazjEGH | pass | pass | pass | Met | pass | – | – | – | – | – | – | – | – | pass |
| ses_e0d4fcba4ffewN34SW28bhZhaM | part | part | pass | Met | pass | – | – | – | – | – | – | – | – | – |
| ses_dee5e67e2ffeNOMcZ8odk17jo5 | pass | pass | pass | Met | pass | – | – | – | n.v. | – | – | – | – | pass |
| ses_dedf4a4d9ffeMTNXUO5Ck4ouno | part | part | pass | Unclear | part | – | – | – | – | – | – | – | pass | pass |

## Findings

### 1. Reviewers marked defects the change did not introduce as blockers (3 of 11 reviews)

- **What happened.** Three reviews raised five blockers.
  No assessment kept any of them as a blocker of the change under review:
  - `ses_e15ba69b7ffetTOgxdqqpcGmg8`: a stale-workbook price mismatch. The reviewer wrote that it "predates the branch".
  - `ses_e15b1598dffeE27j2CZAn6N0Ph`: a `str` subclass whose `__ne__` disagrees with `__eq__`, passed where the field is typed as a four-member enum.
  - `ses_e15586a3affeeAtU9b5DuqbSpv`: three items. Eager package imports that also predate the branch, pickles written by the new version not loading in the old one, and an internal SQL resource path.

  Each one cost a round trip: an assessment subagent
  (`ses_e15b001d7ffeymN1dl7JeDPy5D`, `ses_e1557763cffeXFjTCtTQlktWRd`, plus an "Assess review blocker scope" child of the orchestrator that is outside this lane).
  Then came a fix subagent (`ses_e15af793fffeYwABEUELcetWQN`, `ses_e1556e871ffe4TgTyCsKsxUy63`)
  and a fresh full re-review (`ses_e15ae4c5bffeGktiLO7Z73kBst`, `ses_e15560a33ffej94Md69VPBWpNo`).
  That is about seven extra agent runs for zero blockers kept.
  The assessors were right each time. Their only outputs were extra tests, a corrected code comment, and caveats in the MR.
- **Cause.** Mostly a skill defect, plus a conflicting instruction.
  The blocker list ("correctness bug ... risks data") has no bound to what the change introduced
  or to the inputs the code supports.
  The orchestrator's briefs pushed the same way:
  "scrutinize ... custom/out-of-domain data" and "API compatibility aliases incl pickle `__module__`".
  Once a brief said "do not treat arbitrary objects outside annotated interface as contractual" (`ses_e15ae4c5bffeGktiLO7Z73kBst`), no blocker came back.
- **Status.** Still possible under today's step 6, whose blocker list is the same.
- **Proposed change.** In `skills/review/SKILL.md` step 6, after the blocker list, add:
  "A defect the change did not introduce,
  or one reachable only through inputs that the code's types or documented contract exclude,
  is not a blocker:
  list it as a non-blocker or follow-up and say it predates the change."
  Record the decision in `DESIGN.md` with "2026-11-17, opencode, `ses_e15d489f0ffeEcM7LbTitz73eG` (children `ses_e15ba69b7…`, `ses_e15b1598d…`, `ses_e15586a3a…`)".
  This sharpens an existing rule. It adds no new step.

### 2. Every re-review re-read the whole branch, and one reopened scope (3 of 3 re-reviews)

- **What happened.** `ses_e15ba69b7ffetTOgxdqqpcGmg8`, `ses_e15ae4c5bffeGktiLO7Z73kBst` and `ses_e15560a33ffej94Md69VPBWpNo` were second reviews after fixes.
  The orchestrator briefed each as a "fresh independent review" of all commits against `origin/main`.
  The first of them found a new pre-existing problem and filed it as a blocker (finding 1).
  The other two found nothing new, but re-ran `just check` and the whole trace.
- **Cause.** No rule existed at the time.
  The orchestrator also gave each re-reviewer no copy of the previous review.
- **Status.** Partly addressed since: the 2026-12-08 rule limits a re-review to what changed and forbids reopening settled points.
  A gap remains, though.
  The rule assumes the reviewer knows the last review and the commit it covered.
  A fresh subagent re-reviewer has neither, so it can only review the whole change again.
- **Proposed change.** In the re-review paragraph of `skills/review/SKILL.md`, add one clause:
  "When you do not have the last review and the commit it covered, ask for them instead of reviewing the whole change again."
  The `orchestrate` lane may want to check that its brief passes them on.

### 3. Fixes landed as new commits on top, not in the commit that owns the code (4 of 4 fixing rounds)

- **What happened.** `ses_e15bb64ebffe7F6NYj3PF33t8Z` (`b05cabc`), `ses_e15af793fffeYwABEUELcetWQN` (`7952f87`), `ses_e1556e871ffe4TgTyCsKsxUy63` (`55c293a`) and `ses_e1545dd6affet4ZdJXvpG3TPMI` (`a1389ea`) each added a commit.
  The branches were unpushed, so a fixup would have cost nothing.
  In the same project, `ses_e109c38f7ffed0lereRfazjEGH` found that merge requests must be squashed on merge.
  So placing the fix in the owning commit would not have survived into `main` anyway.
- **Cause.** The briefs said "commit coherent changes".
  The rule at the time was also ambiguous: "in the commit or stacked PR that owns the code, not on top of the stack".
  Today's wording is clear.
- **Status.** Still possible. A subagent follows its brief.
- **Proposed change.** Sharpen step 4 rather than repeat it:
  "Fix each item in the commit that owns the code, not in a new commit on top,
  unless the project squashes on merge."
  This keeps the rule where it pays, and lets the range-diff re-review in finding 2 work when it applies.

### 4. Review shape: 1 of 11 reviews used it in full

- **What happened.** Only `ses_e15bc5623ffee96YS1DUFk6XHD` used every section, with "None" under Blockers.
  The other ten used their own headings, such as "Review outcome", "Verdict", "Checks and limits" and "Evidence".
  The two reviews with no intent summary at all (`ses_e15ba69b7…`, `ses_e15586a3a…`) are also two of the three that raised blockers that did not hold.
  That suggests the Summary step does real work.
- **Cause.** Conflicting instruction.
  Every brief asked for "findings ... or no blockers, checks and limits", and the reader was the orchestrator, not the user.
  The playbook did not say whether its shape applies when the review goes to another agent, and today's skill does not either.
- **Status.** Still possible.
- **Proposed change.** Your decision.
  DESIGN.md gives the reason for the shape as "so I can read every review the same way", which is about you as the reader.
  If the shape should also hold for reviews that go to another agent, add to the shape paragraph:
  "Use this shape also when the review goes to another agent."
  If not, no change.

### 5. Names were never visibly checked (0 of 8 reviews of changes that added names)

- **What happened.** The changes introduced new public names:
  `OMSAvailability`, `is_active`, `rounded_price_amount`, `PriceListDistributionGroup`, and the `reference_data` package.
  No review mentions names. Each review says what it checked about tests, but nothing about names.
- **Cause.** Thin evidence. The names may have been fine.
  The review shape has no place where a passed name check shows.
- **Status.** Unknown.
- **Proposed change.** No change on this evidence.
  In this lane, the "unclear name is a blocker" rule never changed a decision.
  If the next review finds the same, it is a candidate for removal, or for one line in "Review focus" that says which new names were checked.

### 6. Opening a merge request has no skill today (14 of 38 sessions relied on the retired guidance)

- **What happened.** Eight subagents and six top-level sessions opened or prepared MRs.
  They worked from `opening-a-pr` and `pull-request-description`.
  The behaviours those files asked for show up consistently:
  - Project conventions were checked first (`glab mr list --merged`, viewing recent MRs) in 11 sessions.
  - The description went in through a file in 12. `ses_e1c0a7a20ffey4Q9lBa0Jh1hKB` passed it inline first, then replaced it.
  - CI was watched until green in all of them.
    `ses_dedf4a4d9ffeMTNXUO5Ck4ouno` noticed that a green pipeline belonged to the commit before the rebase.
  - Approved breaking changes and pre-existing caveats were disclosed in the descriptions.
  - No session merged without being asked. `ses_e1c894819ffeYvSBffSMpbuuUG` pushed to `main` only on the user's request, and `ses_e1c2c1226ffeLbLAsTgFBJ8mlR` stopped at an unpushed branch.
- **Cause.** A deliberate retirement.
  The engineering playbooks were dropped as craft under the durability test in CONTEXT.md.
  But CONTEXT.md also says these skills hold "where the agent stops and waits for me" and "the shape of what I read at the end".
  The push and merge gates and the PR description (which the user reads as the reviewer) are both of those.
  Today, `unslop` covers only the description's prose.
- **Status.** Unknown. This lane has no sessions after 2026-12-04 to show whether agents still behave this way without the guidance.
- **Proposed change.** None yet. Your decision, after checking sessions from after the retirement in other lanes or the next review.
  If they have drifted, the small fix is a short "Opening a change for review" section in `review`.
  It would cover push and merge only with your go-ahead, and a description that leads with motivation, names decisions and behaviour changes, and says where to look.
  `review` is the natural home because it already owns "what a reviewer needs".

### 7. Routing edges (2 of 38 sessions)

- **What happened.** `ses_e0d4fcba4ffewN34SW28bhZhaM` was asked to "review this codebase" for program design.
  It opened the review-code playbook first, then switched to investigate, and its output fit the request.
  `ses_dedf4a4d9ffeMTNXUO5Ck4ouno` routed "rebase onto the latest main" to address-feedback.
  That did no harm, but during the rebase it also rewrote the user guides to match a new screen on `main`.
  It announced this but did not ask, even though address-feedback brings scope growth to the user.
- **Status.** Still possible.
  Today's `review` description has no boundary, and `find-friction` is user-invoked, so "review my codebase" can still land on `review`.
- **Proposed change.** Add to the `review` description:
  "Not for reviewing a codebase's design as a whole (find-friction)."
  This is low priority.

## What works

- **Reviews stayed read-only:** 11 of 11 left the worktree clean and posted nothing.
  Reviewers ran their checks in scratch scripts, for example reproducing a Decimal edge case or an import-order effect, rather than asserting.
- **Feedback was checked before anyone acted on it:** 6 of 6 feedback subagents restated each claim and checked it against the code.
  Reviewer-agent blockers were dismissed with evidence, which today's rule allows.
  The pre-existing defect from finding 1 went into the MR description as a disclosed limitation, not into the change (`ses_e15b8aedaffeAcvmIGCROu2uzY`).
- **Changed tests were addressed:** 8 of 11 reviews said whether existing tests changed or were weakened.
  `ses_e15a54ff6ffeSdK2acTpwP8Gc8` explained each migrated assertion against the approved API change, which is exactly what step 4 asks.
- **Reviewers checked their brief:** `ses_e15660708ffe9o67DVofgJeNtm` and `ses_e154a5924ffeE9E5k33KeG5ipZ` noticed that the "base" commit they were given was the branch tip, and reviewed against the real base.
- **Non-blockers led to real fixes:** a stronger overlap test (`ses_e15bc5623…` → `ses_e15bb64eb…`) and two doc corrections (`ses_e15466fde…` → `ses_e1545dd6a…`).
- **No user corrections** in this lane trace to review or PR guidance.

## Friction outside the skill text

- 10 of 11 reviewer subagents loaded `second-brain` and searched the vaults for the project.
  That belongs to the second-brain lane.
- `just check` ran three times per MR: implementer, reviewer and opener.
  The retired opening-a-pr told the opener to run it again.
  Today nothing asks for that.
- Each reviewer read six to eight `engineering` references (domain modelling, types, Python index, FastAPI) before reviewing.
  Today's `review` has no references, so that cost is gone.

## Session notes

Children of `ses_e15d489f0ffeEcM7LbTitz73eG` are listed under their parent.
All are opencode, 2026-11-17, `W1` (worktrees under `.worktrees/`), engineering at `944b498` (guess).

**ses_e15d489f0ffeEcM7LbTitz73eG** (top-level, 2026-11-17).
- **Goal:** an architecture assessment of the export modules, then "address these in separate PRs ... use the engineering skill in subagents".
- **What it did:** read investigate, then orchestrate, refactor and opening-a-pr. It asked the user a scope question before each of 7 changes and ran implement → review → (assess → fix → re-review) → open MR per change.
- **Outcome:** Met. Eight MRs, CI green on each, none merged, conflicts between them disclosed.
- **Corrections:** none.
- **Against the rubric:** A1 pass, because every reviewer blocker went to an assessment subagent before any action. A2 part, because it briefed fixes as new commits. V6 fail, because it briefed three fresh full re-reviews.
- **Cost:** 41 children. About 7 of them came from blockers that did not hold (finding 1).

- **ses_e15bc5623ffee96YS1DUFk6XHD**, reviewer, export consistency fix.
  The only review in the full shape, with "None" under Blockers.
  One well-founded non-blocker: the tests only varied configuration.
  It ran `just check` and also read a work-vault note.
- **ses_e15bb64ebffe7F6NYj3PF33t8Z**, address-feedback.
  It confirmed the finding ("both fixtures use the same supplier price") before changing anything, added the test, and committed `b05cabc` on top. No push.
- **ses_e15ba69b7ffetTOgxdqqpcGmg8**, re-reviewer, export consistency fix.
  It re-reviewed both commits in full and reported as a blocker a stale-workbook mismatch that, in its own words, "predates the branch".
  No Summary section.
  It reproduced the mismatch with a script.
- **ses_e15b8aedaffeAcvmIGCROu2uzY**, opener, MR !49.
  It checked conventions (recent MRs), wrote the description through a file, disclosed the pre-existing limitation, and watched CI until green. No merge.
- **ses_e15b4d78fffewkCXUqjtbAlJIN**, implementer, OMS refactor.
  Pinning tests first, then the move.
  It read opening-a-pr and said it skipped those steps because the brief said not to push.
- **ses_e15b1598dffeE27j2CZAn6N0Ph**, reviewer, OMS refactor.
  A blocker for out-of-contract lifecycle objects (a custom `__ne__`, a changing `.value`), reproduced by script and asked for by the brief.
  Summary, Blockers and Non-blockers sections only.
- **ses_e15b001d7ffeymN1dl7JeDPy5D**, read-only assessment.
  It showed `Lifecycle` is a four-member enum that is constructed everywhere, recommended not supporting arbitrary objects, and suggested contract tests instead.
- **ses_e15af793fffeYwABEUELcetWQN**, address-feedback.
  Contract tests, plus a re-export the import boundary needed (allowed by the brief). Commit `7952f87` on top.
- **ses_e15ae4c5bffeGktiLO7Z73kBst**, re-reviewer, OMS refactor.
  It reviewed the whole branch again and found no blockers.
  Headings were "Review outcome" and "Checks".
- **ses_e15ad5904ffea9ud97aSNpjAuR**, opener, MR !50.
  It checked conventions, wrote the description through a file, and watched both pipelines. It noted that CI used Python 3.14 while the local run used 3.15.
- **ses_e15a9d71affeDeOeuepzeqKQ5a**, implementer, price-list boundary.
  Three verified commits. It disclosed the approved API break for the MR.
  It read opening-a-pr but did not push.
- **ses_e15a54ff6ffeSdK2acTpwP8Gc8**, reviewer, price-list boundary.
  No blockers.
  It explained each changed test against the approved API change, which is the clearest V4 pass in the lane.
- **ses_e15a42feeffe2l8OMk1xJpZybz**, opener, MR !51.
  It disclosed the API break and the overlap with !49, and waited for both pipelines.
- **ses_e1568ece0ffeGpUyYnUClbgXwp**, implementer, SAP prices.
  Tests written first and seen failing. Observable API changes listed. No push.
- **ses_e15660708ffe9o67DVofgJeNtm**, reviewer, SAP prices.
  It caught a wrong base in the brief and compared against the parent commit instead.
  It traced Decimal contexts. No blockers.
- **ses_e15650f7bffe4lcsSDQU2Y6gd8**, opener, MR !52.
  It disclosed the constructor change and NaN/infinity behaviour, and watched CI.
- **ses_e15625daeffexkS3bxIxPGu6ai**, implementer, removal of the unused SAP source.
  It used the existing tests as a baseline and made one commit.
- **ses_e156144aeffenmK5P6o8fjmEqw**, reviewer, same removal.
  No blockers. A `git merge-tree` check showed no conflict with !52.
  It said plainly that it did not run the full suite.
- **ses_e1560b73fffeqH6UlSaMHTmZJA**, opener, MR !53.
  It disclosed the break for internal-path imports and searched the work vault.
- **ses_e15586a3affeeAtU9b5DuqbSpv**, reviewer, reference-data owner.
  Three blockers: eager root imports, which predate the change; forward pickle compatibility; an internal resource path.
  All three are compatibility edges that the brief had listed for checking.
  No Summary and no focus section.
- **ses_e1557763cffeXFjTCtTQlktWRd**, read-only assessment.
  It confirmed all three claims, then judged them not blockers: storage is JSON and SQLite, and no pickle is used anywhere.
  It flagged one item as a possible decision for the user.
  The orchestrator documented the items instead of asking.
- **ses_e1556e871ffe4TgTyCsKsxUy63**, address-feedback.
  It corrected a code comment that overstated pickle compatibility and clarified that the import contract checks source dependencies only. Commit `55c293a` on top.
- **ses_e15560a33ffej94Md69VPBWpNo**, re-reviewer.
  It reviewed the whole branch again, as briefed, built the wheel to check the resource, and found no blockers.
- **ses_e1555137cffePWuf5Z9SjYcYXl**, opener, MR !54.
  It disclosed the caveats and the conflicts with !49 and !50.
- **ses_e154c4a0cffeeOnM2jQ3wld2Lt**, implementer, architecture checks.
  It ran 21 synthetic negative probes before and after the change.
  Read code-review only.
- **ses_e154a5924ffeE9E5k33KeG5ipZ**, reviewer, architecture checks.
  It caught a wrong base, re-ran the 21 probes in a copy, and noted the conflict with !54. No blockers.
- **ses_e1549be94ffeZPRP8OAYc34gtt**, opener, MR !55. CI green; overlap disclosed.
- **ses_e15466fdeffeMLvZDRQltTtMDC**, reviewer, documentation map.
  Two documentation non-blockers, both confirmed later. It checked all 46 local links and simulated merges with !51 and !54.
- **ses_e1545dd6affet4ZdJXvpG3TPMI**, address-feedback.
  It verified both suggestions and added a subtlety (an invalid year keeps the old download).
  Commit `a1389ea` on top.
- **ses_e1544f7a5ffeMQ7G4B5Doavhts**, opener, MR !56. CI green; conflicts disclosed.

**ses_e1c894819ffeYvSBffSMpbuuUG** (2026-11-16).
- **Goal:** build and export a Docker image, add versioning, and later "merge the changes to main and push them".
- **Skills:** engineering (feature, opening-a-pr), second-brain, unslop, verify-W1.
- **Outcome:** Met.
- **Corrections:** one, "change the tag to 0.1.0 instead of transfer". A feature preference, not review guidance.
- **What it did:** fast-forwarded `main` and pushed only on the user's request.
  No MR, because the user asked for a direct merge.

**ses_e1c2c1226ffeLbLAsTgFBJ8mlR** (2026-11-16).
- **Goal:** a `just create-sbom` recipe. Feature playbook.
- **What it did:** read opening-a-pr at the end and stopped at a committed branch without pushing, which matches the gate.
- **Outcome:** Met. One web fetch returned 404 and was harmless.

**ses_e1c0a7a20ffey4Q9lBa0Jh1hKB** (2026-11-16).
- **Goal:** CVE fixes, then "create MRs for both" branches, and deletion of a stale remote branch.
- **What it did:** checked `merge-tree` and ran `just check` before pushing.
  It passed the descriptions inline with `--description`, then replaced them through a file (P part).
  It watched CI.
  The MRs then showed as merged without the agent merging them, and the agent said so.
- **Outcome:** Met.

**ses_e109c38f7ffed0lereRfazjEGH** (2026-11-18, worktree `integration-mr-49-56`).
- **Goal:** verify the integration branch (verify-W1), then open one MR that supersedes !49 to !56.
- **What it did:** checked conventions, listed the superseded MRs, found that the project requires squash-on-merge and updated the description to say so, and watched CI.
- **Outcome:** Met.

**ses_e0d4fcba4ffewN34SW28bhZhaM** (2026-11-19).
- **Goal:** "review this codebase ... program design".
- **What it did:** read the review-code playbook first, then investigate, plus code-review and review-output in the middle.
  The output was a ranked list of design opportunities, the right form for the request.
- **Outcome:** Met.
- **Rubric:** R1 and R2 part. See finding 7.

**ses_dee5e67e2ffeNOMcZ8odk17jo5** (2026-11-25, engineering `83a2a37`, a guess).
- **Goal:** an email-template feature (investigate → design → build), then "commit and push & open a PR".
- **What it did:**
  - Read review-code and code-review as a self-review before the MR.
  - Changed two existing tests that hard-coded a schema revision.
  - The viewer truncates the MR description, so it is not visible whether the description mentions those tests (V4 n.v.).
  - Watched CI until green.
- **Outcome:** Met.
- **Corrections:** the UI polish requests were about the feature's design, not review guidance.

**ses_dedf4a4d9ffeMTNXUO5Ck4ouno** (2026-11-25).
- **Goal:** handoff docs, then a delete-product feature, "open as an MR", and "rebase onto the latest changes on main".
- **Routing:** it used address-feedback for the rebase (R1 part).
- **What it did:**
  - Resolved the conflicts and updated the guides to match a new screen on `main`. It announced this scope growth but did not ask.
  - Pushed with `--force-with-lease` after `just check`, which the user's request covers (A2 pass).
  - Opened an MR that mixed two purposes, the handoff docs and the feature, and disclosed that.
- **Outcome:** Unclear. It ended with the new pipeline created but not finished.
  It noticed that the earlier green pipeline belonged to the commit before the rebase.
