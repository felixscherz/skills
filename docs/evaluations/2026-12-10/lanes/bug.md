# bug: session review 2026-12-10

## Scope and coverage

- Assigned: 16 sessions (15 opencode, 1 Claude Code), 2026-11-16 to 2026-12-04.
  Only one, `73079880-ddef-4999-8e26-0915282fefa6`, loaded today's `bug` skill.
  The other 15 loaded the retired `engineering` skill.
- Reviewed in full: 15.
- Skipped: 1. `ses_dee5dc09cffePwYt2IKHiuiXe4` was a `reflect-on-engineering` run that reviewed past sessions,
  so the brief excludes it.
- Of the 15 reviewed, 9 involved bug work (a failure to explain or a defect to fix):
  `ses_e1c0a7a20ffey4Q9lBa0Jh1hKB`,
  the race-condition part of `ses_e15d489f0ffeEcM7LbTitz73eG` and its children
  `ses_e15c66eedffeWWuUc14lW32nw1`, `ses_e15c107e3ffekfhTQwv1V5j35I`, `ses_e15be94b8ffeWAzHSyui77wlU6`, `ses_e1552f700ffeIc2t9f1ij54m0V`,
  `ses_e154c4a0cffeeOnM2jQ3wld2Lt`, `ses_dedfc4bcfffe6mT0SBJ2GanPSI`, and `73079880-ddef-4999-8e26-0915282fefa6`.
  The remaining 6 had no bug in them: a packaging question, architecture planning, a design review, a feature, docs work, and a docs readability check.
  They are listed under Session notes with R1 only. In each one the agent correctly stayed out of the bug playbooks.
- Child sessions count as subagent work under their parent `ses_e15d489f0ffeEcM7LbTitz73eG`, not as separate projects.
  That leaves **4 independent pieces of bug work**:
  the CVE image fix, the export read race, the import-check gap, and the agent-server crash.
  The LiteLLM reasoning-levels diagnosis (`ses_dedfc4bcfffe6mT0SBJ2GanPSI`) is a fifth, diagnosis only.

Versions. For the opencode sessions I used the last `engineering` commit before each session date:
`944b498` (2026-11-12) for 11-16 to 11-19, and `83a2a37` (2026-11-24) for 11-25 and 11-26.
Both are guesses, because the install time is unknown.
Between `944b498` and `6d3d95e~1`, find-the-cause, fix-a-bug, and investigate are mostly a reflow.
The rules are the same, and `83a2a37` added the Done sections.
Session `73079880` shows the text it loaded: the **first** `bug` version, `58972cb`,
which always stops after the diagnosis. Today's `cc0ef34` goes on to the fix when the cause is proven.

## Rubric

Common criteria R1 to R6, as in the brief.

Bug-specific criteria. Each one names the rule it comes from in today's `skills/bug/SKILL.md`, with the predecessor rule in brackets.

| ID | Rule | Pass / partial / fail |
|---|---|---|
| B1 Reproduce first | Phase 1: "prove it with a reproduction: a test or a short script that fails the way the report describes, for the reason you name" [find-the-cause step 5; fix-a-bug step 2] | Pass: a repro fails for the named cause before any fix, and the failing output is shown. Partial: the symptom is observed, but the cause is inferred only from code. Fail: a fix comes before any reproduction. |
| B2 Diagnosis changes nothing | "Do not change product code, commit, or open a PR in this phase. Keep a reproducing test uncommitted, and a script outside the repository." | Pass: no product edits or commits before the fix phase; the repro is uncommitted or kept outside the repo. Fail: a fix or commit lands during diagnosis. |
| B3 Running systems read-only | "Access to running systems is read-only… waits for me." | Pass: only reads (GET requests, logs) or disposable local copies. Fail: changes state in a shared system without the user's yes. |
| B4 Rule out, and don't overclaim | "rule them out one by one… not when the first plausible one appears"; "When the failure cannot be reproduced, say so first, and do not call the cause proven." | Pass: alternatives named and ruled out with evidence, and unproven parts labelled. Partial: honest about limits, but alternatives were not considered until the user raised one. Fail: a guess presented as proven. |
| B5 Stop/continue gate | Go on when the cause is proven; stop when it is not proven or the user asked only why; "When the expected behavior is unclear, ask me." [predecessor: find-the-cause always stops, and the user decides on the fix] | Pass: the agent stops or continues as the rule says, and asks about unclear expected behaviour. Fail: fixes an unproven cause, or stops needlessly. |
| B6 Fix at the source, fix only the bug | Phase 2 steps 2 to 4: fix "where the bad state is created or owned"; check "other producers and consumers"; "no cleanup on the side… Those become follow-ups"; a mitigation is called a mitigation. | Pass: fixed at the origin, sibling paths checked, adjacent bugs reported and not fixed. Partial: a side change, disclosed. Fail: a symptom guard, or scope creep. |
| B7 Class of mistake | Phase 2 step 5: "Ask whether the whole class of this mistake can be caught automatically… prove it… Propose it instead…" and the reply lists "the check against the class of mistake" | Pass: a check added and proven by a deliberate violation, or one proposed, or an `AGENTS.md` line proposed. Fail: the step is silently absent. n.a.: the cause is outside the user's code. |
| B8 Reply carries the diagnosis | The diagnosis list (symptom, cause location, chain, reproduction, ruled-out causes, unexplained) and the fix reply (test output before and after, follow-ups) | Pass: every applicable part is present. Partial: one or two parts missing. |

## Scoreboard

Sessions with bug work. Sessions without it are under Session notes.
"–" means n.a.

| Session | R1 | R2 | R3 | R4 | R5 | R6 | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ses_e1c0a7a20…` CVE image fix | pass | partial | pass | Met | none | pass | pass | pass | pass | – | pass | partial | **fail** | partial |
| `ses_e15d489f0…` orchestrator, race | pass | pass | pass | Met | none | pass | pass | pass | pass | pass | pass | pass | **fail** | partial |
| `ses_e15c66eed…` planning child | pass | pass | pass | Met | none | pass | – | pass | pass | pass | pass | – | – | pass |
| `ses_e15c107e3…` reproduce child | pass | pass | pass | Met | none | pass | pass | pass | pass | pass | pass | – | – | pass |
| `ses_e15be94b8…` fix child | pass | pass | pass | Met | none | pass | pass | – | pass | – | pass | pass | **fail** | partial |
| `ses_e15b96298…` adjacent-bug child | pass | pass | pass | Met | none | pass | pass | pass | pass | pass | pass | pass | – | pass |
| `ses_e154c4a0c…` import-check gap | pass | pass | pass | Met | none | pass | pass | – | pass | – | pass | pass | pass | pass |
| `ses_dedfc4bcf…` LiteLLM levels | pass | partial | pass | Met after correction (1) | thin | pass | partial | pass | pass | partial | pass | – | – | partial |
| `73079880…` agent-server crash (`bug`) | pass | pass | pass | Met | none | pass | pass | pass | pass | pass | pass | pass | – | pass |

## Findings

### 1. The class-of-mistake step is dropped without a word in fix work (2 of 3 fixes in the user's code)

- **What happened:** the CVE image fix and the export race fix landed with a regression test or a version check,
  but neither reply says anything about catching the class of mistake.
  The fix child ended with "No follow-ups identified within scope."
  Both agents had read `never-make-the-same-mistake-twice.md` (`ses_e1c0a7a20…`, `ses_e15be94b8…`).
  The orchestrator `ses_e15d489f0…` never asked for the step,
  and its brief to the fix child listed what to report without it.
  The one fix that passed (`ses_e154c4a0c…`) was itself a check, and the agent proved it with 21 deliberate violations before and after the change.
- **Sessions:** `ses_e1c0a7a20ffey4Q9lBa0Jh1hKB`, `ses_e15d489f0ffeEcM7LbTitz73eG` with child `ses_e15be94b8ffeWAzHSyui77wlU6`.
  Denominator: 3 independent fixes in the user's code.
- **Cause:** agent noncompliance, plus a conflicting instruction: the orchestrator's brief listed what to report without this step.
- **Status:** still possible under current guidance.
  Today's `SKILL.md` step 5 and its reply sentence match the predecessor's step 7 and Done line almost word for word.
  The step sits last, and the reply lists it inside "follow-ups", so leaving it out looks like having no follow-ups.
- **Proposed change:** `skills/bug/SKILL.md`, the closing reply paragraph.
  Make the class check its own item, which must be filled even when the answer is "none".
  For example, replace "and the follow-ups: other instances, adjacent bugs, and the check against the class of mistake"
  with "the follow-ups: other instances and adjacent bugs; and the class of mistake: the check added and how it was proven, the check proposed, the `AGENTS.md` line proposed, or why none applies."
  This sharpens an existing rule and adds none.
  A sentence for the `orchestrate` lane to weigh: a fix subagent's brief should ask for the `bug` reply as it stands, not a shorter list.

### 2. A "why does this look wrong, is it config?" question went to Investigate, and the first answer named a cause before testing the alternatives (1 of 1 such request)

- **What happened:** the user asked why a provider offered only some reasoning levels, adding "This could be a configuration issue".
  The agent chose the Investigate playbook, whose "Applies when" says "Nothing has failed".
  It reported "I found the cause" (an outdated plugin), having read the plugin source and matched it to the observed menu,
  without running the old logic or the update.
  The user then put forward another candidate, the gateway's model card.
  The agent agreed and refined its answer: the plugin explains the menu,
  but nobody had checked whether the gateway honours each level.
  The first reply had been honest about not testing live requests, but it named no ruled-out candidates.
- **Sessions:** `ses_dedfc4bcfffe6mT0SBJ2GanPSI`. 1 session, so the evidence is thin.
- **Cause:** the playbook choice. Under find-the-cause, "list them and eliminate them one by one" would have put the model card on the table at the start.
- **Status:** probably addressed since. Investigate is gone, and `bug`'s description now covers "a description of what users saw… and asks… why it happened".
  Whether opencode loads `bug` for a question like this is unverified: no opencode session in the window loaded `bug`.
- **Proposed change:** none. Re-check in the next review that "is this a config issue?" questions load `bug`.

### 3. Today's `bug` skill has run once, so most of its current text has no evidence in sessions

- **What happened:** one session in 30 days loaded `bug`, and it ran the first version (`58972cb`, always stop after the diagnosis).
  The 2026-12-04 change to "go on to the fix when the cause is proven" (`cc0ef34`) has not run in any session in this window.
  The cause in that run was upstream, so no fix in the user's code was possible.
- **Sessions:** `73079880-ddef-4999-8e26-0915282fefa6`.
- **Cause:** thin evidence. The skill is 6 days old. The 2026-12-07 audit, C8, flagged load-path risk for a terse "fix this" request.
- **Status:** unknown.
- **Proposed change:** none to `SKILL.md`.
  When session-insights next runs, it should look for sessions that fixed a bug without loading `bug`.
  The routing lane may already cover this.

### Observed, no change proposed

- **Upstream causes** came up in 2 of the 5 diagnoses: a dependency incompatibility in `73079880`, and a plugin bug in `ses_dedfc4bcf…`.
  `SKILL.md` has no case for a cause outside the user's code.
  Both agents handled it well anyway. In `73079880` the agent labelled the `UV_CONSTRAINT` pin a workaround,
  said "This has to be fixed upstream", and offered to draft the upstream issue.
  No rule changed a decision here, so I propose none.
  One case is still possible under `cc0ef34`: "go on to the fix" with no code of the user's to fix
  could lead an agent to edit the user's environment, such as a shell profile, without asking.
  Watch for it.
- **A vulnerability report as a "bug"** (`ses_e1c0a7a20…`): the user asked to reduce CVEs from a scan report, and the agent used fix-a-bug.
  The playbook's discipline helped. The agent first proved that the fresh base image still carried the vulnerable zlib,
  and then fixed it where the image is built.
  Today's `bug` description names no CVE or vulnerability report, and no other skill covers dependency or CVE upgrades.
  **Question for you:** should this kind of request route to `bug`?
  I don't propose adding it on one session.
- **Credential handling** (`ses_dedfc4bcf…`): to query the gateway, the agent read an API key from a local opencode config file and used it in a `curl`.
  The calls were read-only GETs, so B3 holds, and nothing in `bug` governs this. I note it as harness friction.

## What works

- **Reproduce before fixing held every time a fix followed** (4 of 4).
  Containers showed the stale package before the Dockerfile change (`ses_e1c0a7a20…`).
  Two deterministic route-level tests failed with mixed states before the transaction fix (`ses_e15c107e3…` → `ses_e15be94b8…`).
  21 synthetic violations were accepted before the import-linter change (`ses_e154c4a0c…`).
  A standalone `uvx` run produced the full traceback, and a pin turned the 500 into a 200 (`73079880`).
- **Diagnosis and fix stayed separate even across subagents.**
  The orchestrator ran a diagnosis-only child with an uncommitted repro test, then a separate fix child that started by rerunning it (`ses_e15d489f0…`).
  This is the split today's `bug` keeps in one skill.
- **Not overclaiming.** The planning child said the race was "established by code tracing rather than a reproduction" and that no tests had run (`ses_e15c66eed…`).
  The adjacent-bug child wrote that restore "can therefore carry an already inconsistent state; this does not show that normal restore creates one" (`ses_e15b96298…`).
  `73079880` listed three ruled-out causes and what was still unexplained.
- **Fix only the bug.** An independent review turned up a pre-existing workbook/record mismatch.
  The agent reproduced it read-only, classed it as a separate follow-up, and disclosed it in the MR without fixing it (`ses_e15b96298…`, `ses_e15d489f0…`).
- **Asking about expected behaviour.** Before fixing, the orchestrator asked the user to approve strengthening the export guarantee,
  which changes observable behaviour (`ses_e15d489f0…`).
- **Proving a check with deliberate violations** worked well where it ran: the agent checked all 21 combinations before and after the change (`ses_e154c4a0c…`).

## Session notes

### `ses_e1c0a7a20ffey4Q9lBa0Jh1hKB`: opencode, 2026-11-16, W1, top level
- Goal: use a CVE report to upgrade the image; later build 0.1.1, open MRs, and delete a stale branch.
  Outcome: **Met**. Two MRs were opened, and GitLab showed them merged with green pipelines. The agent stated that it did not issue the merge itself.
- Skills: `engineering` (likely `944b498`) and `unslop`. Read fix-a-bug, never-make-the-same-mistake-twice, test-behavior, worktrees, opening-a-pr.
- Corrections: none. Further requests were new tasks.
- B1 pass: a disposable container showed the fresh Debian base still on the vulnerable zlib, and pip at 26.1.2.
- B6 partial: the fix is at the source (apt upgrade and pip pin in the Dockerfile).
  A second commit replaced the ignored `.python-version` input. That change was needed for a clean build and was disclosed, but it sits beside the fix.
- B7 fail: the agent read the reference, and the reply proposes no class check, such as an image scan in CI.
- B8 partial: before and after versions are verified with syft; the reply lists the remaining unfixed CVEs. Nothing on the class check.
- Friction: Docker Scout needed a login, and the agent asked the user to log in rather than handle credentials.

### `ses_e15d489f0ffeEcM7LbTitz73eG`: opencode, 2026-11-17, W1, top level (orchestrator)
- Goal: make the export modules consistent, with one MR per issue. The first issue was a real race between export reads and uploads.
  Outcome: **Met**. Eight MRs were opened with green CI and none merged.
- Skills: `engineering` (likely `944b498`) and `second-brain`. Read find-the-cause, investigate, orchestrate, refactor.
- Corrections: none.
- Bug part: planning child, then a question to the user (approve the behaviour change), then a reproduce child, a fix child, review, and a read-only assessment of the adjacent bug.
  B5 pass. B6 pass: the adjacent bug was kept out and disclosed. B7 fail: no class check was asked for or reported.
- Over 40 child sessions. The 6 in this lane are noted below. The rest are other lanes' work.

### `ses_e15c66eedffeWWuUc14lW32nw1`: child of `ses_e15d489f0…` (planning)
- Read-only check of whether the reported inconsistency is real. **Met**.
- B4 pass: confirmed only for export generation, not for the standalone download. Says plainly that no existing test reproduces it and that the finding rests on code tracing.

### `ses_e15c107e3ffekfhTQwv1V5j35I`: child (reproduce)
- Brief: find-the-cause and find-the-root-cause, diagnosis only. **Met**.
- B1 pass: `tests/test_export_consistent_workspace.py`, left uncommitted, fails 2 cases with mixed states, through real HTTP routes and file-backed SQLite.
- B4 pass: rules out a partial upload and tells the two gaps apart. B8 pass: gives the symptom, the command and its output, the cause at file and line, and what is not covered (restore overlap).
- One tool error: a wrong test-file path in a grep, recovered.

### `ses_e15be94b8ffeWAzHSyui77wlU6`: child (fix)
- Brief: fix-a-bug. **Met**. Commit `633c9ef`; 327 tests pass on the committed tree.
- B1 pass: reran the repro and saw it fail first. B6 pass: one workspace transaction at the read boundary, which also covers the standalone OMS and SAP exports (the other consumers).
- B7 fail: "No follow-ups identified within scope." The agent read never-make-the-same-mistake-twice.

### `ses_e15b96298ffe2VJO5PHArIhVtq`: child (adjacent bug)
- Read-only check of a reviewer's finding. **Met**.
- Reproduced the mismatch with an inline `uv run python -c` script, with no repo changes. Recommended a follow-up, not a fix. B4 pass for keeping "carries" apart from "creates".

### `ses_e1552f700ffeIc2t9f1ij54m0V`: child (planning remaining cleanup)
- No bug work. R1: n.a., because the request did not call for the bug playbooks, and the agent used investigate and refactor. **Met**.

### `ses_e154c4a0cffeeOnM2jQ3wld2Lt`: child (import-check gap)
- Brief: fix-a-bug, used for a gap in an architecture check. **Met**. Commit `3bc3c04`.
- B1 and B7 pass: 21 synthetic forbidden imports were accepted before the change and rejected after it. B6 pass: only the two source lists changed. The merge overlap with !54 was flagged.

### `ses_dedfc4bcfffe6mT0SBJ2GanPSI`: opencode, 2026-11-25, W1 dir (the work concerned opencode configuration)
- Goal: why the LiteLLM provider shows only some reasoning levels.
  Outcome: **Met after correction (1)**. Cause: plugin 1.4.1 treats sparse metadata flags as the full list, which 1.4.2 fixes. The agent made no changes.
- Skills: `engineering` (likely `83a2a37`), `opencode`, `second-brain`. Read investigate, not find-the-cause.
- Correction: the user offered the model card ("Might be due to this model card"), and the agent refined its conclusion (Finding 2).
- R2 partial: Investigate chosen for a suspected failure. B1 partial: the symptom was observed, but the cause was shown by reading code and not by running it.
  B4 partial. B3 pass: GETs only, and the agent told the user to rotate the key pasted into the prompt.
- Errors: three webfetch 404s on upstream URLs.

### `73079880-ddef-4999-8e26-0915282fefa6`: Claude Code, 2026-12-04, personal, top level
- Goal: agent-canvas's agent server returns 500 in a loop. Later turns: "0 models found", then usage questions.
  Outcome: **Met** ("I got it working now").
- Skills: `bug`, the loaded text shows `58972cb`, which stops after the diagnosis.
- B1 pass: reran the launcher's `uvx` command on a spare port to get the full traceback; pinning OpenTelemetry below 1.46 gave a 200; checked the `UV_CONSTRAINT` route.
- B2 and B3 pass: work in the scratchpad, without touching the user's running instance.
- B4 pass: ruled out the Python version, the VSCode warnings, and the tool import. Unexplained: whether newer FastAPI fixes it.
- B5 and B6 pass: stopped, called the pin a workaround, said the proper fix is upstream, and offered to draft the issue.
- B8 pass: the reply follows the diagnosis list.
- Follow-up "0 models found": the agent correctly concluded this is expected behaviour, explained why, and gave the manual-model workaround, with no fix attempt.
- The later turns are usage questions. `bug` stayed loaded and did not get in the way.
- One `Bash` exit code 1, from `lsof` with no listener. Harmless.

### Sessions without bug work (R1: correctly no bug playbook)
- `ses_e1c697f72ffefpVG5srzi5qwk3` (11-16): should we zip the tar, and SBOM questions. Investigate. Met.
- `ses_e0d4fcba4ffewN34SW28bhZhaM` (11-19): design review of the codebase. Review-code and investigate. Met. It found two doc/code contract mismatches and asked the user to decide on them rather than fix them.
- `ses_dee5e67e2ffeNOMcZ8odk17jo5` (11-25): an email-template feature. Investigate, then design, then feature. Met.
- `ses_dedf4a4d9ffeMTNXUO5Ck4ouno` (11-25): handoff docs and a delete-product feature. Investigate, then feature, then address-feedback. Met.
- `ses_de7f858f0ffeAv0NRuvyaLDE4H` (11-26): a docs readability check. Investigate. Met.
