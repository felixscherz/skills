# orchestrate: session review 2026-12-10

## Scope and coverage

- Assigned: 10 sessions.
  6 loaded today's `orchestrate` skill (Claude Code).
  4 are opencode sessions that used the retired `engineering` skill's `playbooks/orchestrate.md` (read at `6d3d95e~1`).
- Reviewed in full: 9.
  - Current skill: `70904f3a-d1ef-48e6-a907-2ed9096390b6`, `99b3069c-04f2-4ac6-89a1-42c2ecda085d`,
    `ed93eda6-85a3-4cc3-ad3a-69fe4e95d584`, `b2524322-858f-4c2a-851e-abb64e73820e`,
    `d69f6d41-96a5-4889-a8b6-25d6198f73c8`, `a85c9d51-e966-4402-91aa-9ab4d4d99ee6`.
    For each one I checked the opening brief of every subagent child (65 in total) for the user's words, and read the reports as they came back in the parent.
  - Predecessor: `ses_e15d489f0ffeEcM7LbTitz73eG` (parent) and its children `ses_e15c66eedffeWWuUc14lW32nw1` and `ses_e154c4a0cffeeOnM2jQ3wld2Lt`.
    I read all 41 child briefs, plus the final replies of all 41 children.
- Skipped: 1.
  `ses_dee5dc09cffePwYt2IKHiuiXe4` was itself a review of past sessions (`reflect-on-engineering`),
  and it read `orchestrate.md` only as material for that review.
- Partial or outstanding: none.
- Routing cross-check: I listed every session in `inventory.json` with 3 or more subagent children.
  Only two did not load `orchestrate`: `82b92bc9-8ab5-43e4-b8d7-749d1d620c3f` and `b2b73bfb-7125-451f-9829-dd56a8689663`.
  Neither was spreading work across agents.
  One used a page-fetch helper, and the other used `goldfish`'s own fresh readers.
  Skipping `orchestrate` was correct in both.

Likely skill versions.
I matched each version against the text loaded in the session.
- `70904f3a` and `99b3069c` (12-05 and 12-06) loaded text that has "read-only verifier" and "Self-review" but no Reviewed-stack, so it is `eff5d87`.
  `99b3069c` ran after `54ce6a1` was committed, so the installed copy lagged behind the repo.
- `ed93eda6`, `b2524322` and `d69f6d41` (12-07 and 12-08 morning) have Reviewed-stack but no "Read every report as claims", so they are `54ce6a1`.
- `a85c9d51` (12-08 16:05) has "Read every report as claims", so it is `787d1af`.
  That is today's text, apart from the description edit in `8e6fa70`.

## Rubric

Common criteria (from the brief):
R1 Routing, R2 Right part, R3 Gates, R4 Outcome, R5 Corrections caused by the skill, R6 Cost and friction.

Criteria specific to this skill.
Each names its source in `skills/orchestrate/SKILL.md`, with the predecessor rule in brackets.

| ID | Rule | Pass | Partial | Fail |
| :-- | :-- | :-- | :-- | :-- |
| O1 Pattern fits | "Choose a pattern": "When I name a pattern, use it. Otherwise, pick from this table, and stay single-threaded when nothing in it fits clearly." [engineering: "pick the playbook that fits it"] | The pattern matches a table row, or the one the user named | Fits, but more agents than the task needs | Spreads simple or coupled work across agents, or ignores a named pattern |
| O2 Pattern stated first | "Before spawning anything, tell me in one or two sentences which pattern you chose and why." [step 1: write the scope and wait; step 4: "Tell the user the phases in one line"] | A text message naming the pattern and the reason comes before the first spawn | The arrangement is described but has no name or reason, or comes only after some spawns | Agents are spawned with no prior message |
| O3 Briefed with my words | "quote my request, its constraints, and the context that matters verbatim in each subagent's prompt. Do not summarize or paraphrase it." [step 5: "the agreed scope and every decision the user made so far, word for word"] | Every brief carries the user's request and decisions verbatim | Some briefs paraphrase | Briefs carry no user words |
| O4 Reports read as claims | "Read every report as claims": "Check what it says it did against the diff and the checks before building on it"; scope growth is a proposal; a new requirement goes to the user [step 7: check the reply against scope] | The coordinator checks reports (merge plus checks, its own spot checks, an independent verifier) before relaying or building on them | Some claims are relayed unchecked | Reports are relayed as fact, or scope growth is accepted without judgement |
| O5 Lanes partitioned | Parallel lanes steps 1-3: an interface written to a file before lanes start, each lane in its own files or worktree, integration checks in the main thread [worktree per task, `STATUS.md`] | All three hold | Lanes isolated, but no interface written down | Lanes overlap or are merged unchecked |
| O6 Fresh, bounded verification | Builder and verifier steps 2-4, Specialist reviewers step 4: read-only, clean context, rerun only what changed, at most three rounds [step 8: fresh reviewer] | Fresh read-only verifiers, loop of three rounds or fewer | Verification present but fixes are not rechecked | No independent check, or an unbounded loop |
| O7 Judgement stays with the user | Council step 4; "A requirement that is not in my request ... goes to me" [steps 1 and 9: the user decides scope and its growth] | Choices and scope growth come back as decisions, or are recorded as assumptions under `delegate` | Recorded late | A subagent's scope or choice is adopted silently |

Not marked down, because `DESIGN.md` leaves these out on purpose:
how each worker does its craft, and harness mechanics such as worktrees, model choice and usage limits.

## Scoreboard

P = pass, ~ = partial, F = fail, – = n.a.

| Session | Ver. | R1 | R2 | R3 | R4 | R5 | R6 | O1 | O2 | O3 | O4 | O5 | O6 | O7 |
| :-- | :-- | :-: | :-: | :-: | :-- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| ses_e15d489f (opencode, pred.) | engineering | P | P | P | Met | none | ~ | P | P | ~ | P | P | P | P |
| 70904f3a | eff5d87 | P | P | P | Met | none | ~ | P | ~ | P | P | P | ~ | P |
| 99b3069c | eff5d87 | P | P | P | Met | none | P | P | P | P | P | P | P | P |
| ed93eda6 | 54ce6a1 | P | P | P | Met | none | ~ | P | F | P | ~ | – | – | P |
| b2524322 | 54ce6a1 | P | P | P | Met after 1 correction (not the skill's) | none | P | P | P | P | P | – | – | P |
| d69f6d41 | 54ce6a1 | P | P | P | Met | none | P | P | ~ | P | P | ~ | P | P |
| a85c9d51 | 787d1af | P | P | P | Met | none | P | P | F | P | P | – | – | P |

The children `ses_e15c66ee` (read-only planning) and `ses_e154c4a0` (one scoped build) are scored as subagent behaviour.
Both stayed inside their brief, made no state change beyond it, and returned the evidence and decisions they were asked for.

No user correction in these 7 sessions was about how the work was orchestrated.

## Findings

Ranked by frequency, then cost.

### 1. The pattern is not stated before spawning

- What happened: the coordinator spawned agents without first naming the pattern.
  This is 2 fails and 2 partials of the 6 sessions under the current skill.
  - `ed93eda6` started 12 agents in the first tool batch and described the arrangement only afterwards.
  - `a85c9d51` started 4 lanes with no prior message.
    This session was on today's text (`787d1af`).
  - `70904f3a` said "four parallel builder lanes" just before spawning, but gave no pattern name and no reason.
  - In `d69f6d41`'s first phase, the only message was "Starting the five reviewers now".
    Its second phase stated the pattern and the reason properly.
  - Both fails came when the user's own words already set the shape: "Use a subagent per paper" and "Orchestrate".
  - `99b3069c` and `b2524322` complied fully.
- Cost: none observed.
  No user redirected a pattern in any of the 6 sessions, including the 2 where it was announced properly.
  The rule never changed a decision here.
- Cause: agent noncompliance.
  The rule may also read as optional when the user has already said how to split the work.
- Status: observed under current guidance (`a85c9d51`), and still possible.
- Proposed change: ask the user.
  `DESIGN.md` calls this one of the two rules "about me", so it should not be removed silently.
  - If kept, sharpen the sentence in `skills/orchestrate/SKILL.md` ("Choose a pattern") to:
    "Before the first spawn, even when I named the pattern or only said to orchestrate, tell me in one or two sentences which pattern you chose and why."
  - If the user does not use the announcement to redirect, it is a removal candidate:
    in 6 sessions, it never changed a decision.

### 2. A subagent's stated limits were dropped when its findings were passed on

- What happened: in `ed93eda6`, the coordinator's report said "Each paper was read in full".
  - Several paper agents had said they read the text "through a fetch tool that summarises pages", and no agent saw the figures.
    4 of the 12 children used WebFetch heavily.
  - The caveat reached the user only the next day, when the files were committed as `docs/evaluations/2026-12-08`.
- Frequency: 1 of 6.
  In the 3 research fan-outs, `b2524322` checked one claim and dropped another (the `handoff` listing),
  and `a85c9d51` spot-checked three citations itself.
- Cause: skill gap at that version.
  "Read every report as claims" arrived in `787d1af` the next morning, partly from this very research.
  Its wording, "against the diff and the checks", still assumes code.
  It says nothing about keeping the limits a report states about itself when its findings are passed on.
- Status: partly addressed since (`a85c9d51` complied).
  The gap for research and analysis reports is still possible under the current text.
- Proposed change: `skills/orchestrate/SKILL.md`, "Read every report as claims".
  Replace "Check what it says it did against the diff and the checks before building on it." with:
  "Check what it says it did against the diff, the checks, or the sources it cites before building on it, and keep the limits it states about its own work when you pass its findings on."
  This changes one sentence and adds no rule.

### 3. Parallel lanes ran without a written interface, and integration found the gap

- What happened: in `d69f6d41`, the three fix lanes were partitioned by area only in a chat message.
  At merge, the coordinator found a conflict neither lane could see: one lane added a new kind of relationship target, and another lane's new match did not handle it.
  The coordinator fixed it in the main thread.
- Frequency: 1 of the 3 sessions with code lanes.
  `70904f3a` wrote `docs/specs/modules.md` plus port contracts before the lanes started.
  `99b3069c` used the agreed spec as the interface.
- Cause: thin guidance at that version.
  `54ce6a1` said only "write down the interface".
  `787d1af` now requires a file holding "who owns which files, the public names, and the shared types", which covers this case.
- Status: addressed since.
  No session with code lanes has run since `787d1af`, so this is untested.
- Proposed change: none.

### 4. Fixes from specialist review were not rechecked by the lens that found them

- What happened: in `70904f3a`, the conformance reviewer found two defects at module seams.
  The fix lanes were merged on `make check` alone, with no lens rerun.
  An integration lane and the coordinator's own run of the scenario came later and passed.
- Frequency: 1 of 6.
  `99b3069c` and `d69f6d41` re-verified every fix round, with at most 3 rounds per lane.
- Cause: agent noncompliance.
  The loaded super-team text said "until every reviewer signs off".
- Status: still possible.
  Today's text ("rerun only the lenses that found a blocker") states it plainly.
- Proposed change: none. The rule exists.

### 5. Harness friction outside the skill's scope

- Usage limits cut lanes off: `70904f3a` three times and `99b3069c` once.
  Sessions also ended with verifiers still running (`d69f6d41`).
  - In `70904f3a`, three cut-off lanes "left no worktrees behind" and had to start again.
    After that, the coordinator told every lane to commit after each working piece.
- Subagent outputs written only to the scratchpad were lost overnight in `ed93eda6`,
  and the coordinator rebuilt them from the child transcripts.
  `b2524322` warned the user about the same risk.
- Cause: harness and environment.
  `DESIGN.md` leaves harness mechanics out on purpose.
- Proposed change: none to `orchestrate`.
  If it keeps happening, it belongs in the user's global instructions, not this skill.

### Observations without a proposed change

- Read-only research fan-out is the most common use, at 3 of 6 sessions (`ed93eda6`, `b2524322`, `a85c9d51`), plus this review.
  The table has no row for it, so agents call it "parallel lanes".
  Its code-oriented steps (interface file, worktrees) do not apply.
  Every coordinator adapted on its own: `a85c9d51` used a shared `BRIEF.md` as the interface.
  No failure came from it, so no change.
- In the predecessor session `ses_e15d489f`, the user asked to go "one by one".
  The coordinator branched all 8 MRs from `origin/main`, and it disclosed in its final report that several of them conflict with each other.
  The user raised no objection.
  The reviewed-stack pattern (`54ce6a1`) now covers stacking when it is asked for.
  The evidence is thin, so no change.

## What works

- **Briefing with the user's words works, and the change is visible.**
  Under the predecessor, only 5 of 41 child briefs in `ses_e15d489f` carried the user's words.
  The rest were compressed paraphrases of scope and decisions, for example "User explicitly approved ...".
  Under the current skill, 64 of the 65 child briefs in the 6 sessions carry the request verbatim, either in the brief or in a shared `BRIEF.md`.
  The one exception is `99b3069c`'s goldfish re-reader, which was spawned under `goldfish` before `orchestrate` loaded, and which by design gets no context.
  Most also carry the user's later instructions verbatim: "Please use the simplestoptions ..." in `99b3069c`, and "I delegate this to you, be thogourgh" in `b2524322`.
  Verifier briefs in `d69f6d41` carry even the findings verbatim.
  Keep the rule.
- **Checking before building on a report**, in 6 of 7 sessions:
  - merging each lane and running the full check: `70904f3a`, `99b3069c`, `d69f6d41`;
  - the coordinator running the end-to-end scenario itself before reporting: `70904f3a`, `99b3069c`;
  - an independent subagent assessing reviewer claims before acting on them: `ses_e15d489f`;
  - spot-checking findings against code or sources: `d69f6d41`, `b2524322`, `a85c9d51`.
- **Verification loops stayed bounded.**
  Lanes took 1 to 3 verifier rounds (`99b3069c`, `d69f6d41`).
  Cross-lane defects were routed through the coordinator, which chose the approach, and never went from lane to lane (`d69f6d41`).
- **Gates held.**
  - Nothing was pushed or merged without a request.
  - `d69f6d41` brought a ranked list before changing anything.
  - `ses_e15d489f` asked the user before each MR.
  - `a85c9d51` asked for plan approval before editing the vault.
  - The two delegated runs (`70904f3a`, `b2524322`) listed every decision made in the user's place.
- **Routing was clean.**
  The skill loaded in every session where work was spread across agents, and in no session where it was not.

## Session notes

### ses_e15d489f0ffeEcM7LbTitz73eG (opencode, 2026-11-17, W1, predecessor)

- Goal: an architecture review of the export modules, then "address these in separate PRs, go one by one and use the engineering skill in subagents ... create a merge request with glab CLI".
- Outcome: Met.
  Eight merge requests were opened, each reported with green CI and left unmerged.
  The CI status comes from the PR-opening subagents' replies and was not re-checked here.
  The final reply discloses the conflicts between MRs.
- Skill: `engineering` with `playbooks/orchestrate.md`, `refactor.md`, `opening-a-pr.md`, `find-the-cause.md` and `references/worktrees.md`.
- Corrections: none. The session had two user messages.
- Process: per MR, the coordinator ran a read-only planning subagent, asked the user one question, created a worktree, updated `STATUS.md`, then ran builder, fresh reviewer, address-feedback and re-review, and finally a PR-opening subagent.
  It did no phase work itself, as the playbook required.
  - A reviewer found a pre-existing mismatch. The coordinator kept it out of scope and disclosed it in the MR (O7 pass).
- O3 partial: 5 of 41 briefs quote the user.
  The later briefs are telegraphic paraphrases ("For orchestrator load engineering+unslop, opening-a-pr. Work only ...").
  One user choice was quoted verbatim; the others were paraphrased as "User explicitly approved ...".
- R6 partial: 41 subagents for 8 MRs; the documentation-only MR alone used 4.
  The playbook's "do not do phase work yourself" required this, and today's skill drops that rule.
- Children: `ses_e15c66eedffeWWuUc14lW32nw1` confirmed the issue read-only and flagged that the fix needed the user's sign-off.
  `ses_e154c4a0cffeeOnM2jQ3wld2Lt` reproduced the gap before and after its change (21 synthetic probes), committed it, and did not push.
  Both stayed inside their brief.

### 70904f3a-d1ef-48e6-a907-2ed9096390b6 (Claude Code, 2026-12-05 to 12-06, P1)

- Goal: a delegated rebuild of the product focused on modular primitives ("I delegate this to you, orchestrate as you see fit").
- Outcome: Met.
  - 8 modules were built on the local branch `product`, and `make check` passed with 737 tests.
  - The coordinator ran the 10-step scenario itself.
  - It was later fast-forwarded to `main` on the user's request, and not pushed.
- Skills: `delegate`, `orchestrate` (`eff5d87`), `groove`.
- Corrections: none about orchestration.
  One later user error report concerned model-provider advice.
- Process: the coordinator built the skeleton and the interface first (`docs/specs/modules.md` and port tests), then ran:
  - 4 phase-1 lanes in worktrees;
  - 3 phase-2 lanes;
  - 3 read-only specialist reviewers;
  - 3 fix lanes partitioned so no two edited the same files;
  - an integration lane.
  It merged each lane and ran `make check` every time.
- O2 partial: "Phase 1 starts now: four parallel builder lanes in isolated worktrees", with no pattern name or reason.
- O6 partial: fix lanes were merged without rerunning the lenses that found defects.
- R6 partial: three usage-limit stops; three lanes were restarted from scratch.
  The coordinator then made lanes commit after every working piece.

### 99b3069c-04f2-4ac6-89a1-42c2ecda085d (Claude Code, 2026-12-06 to 12-07, P1)

- Goal: `/orchestrate Please implement this what we decided on`, after a goldfish read of a spec and "use the simplestoptions for everything".
- Outcome: Met.
  - All lanes were merged on `pi-agent`: `make check` passed with 745 tests and the container tests with 112.
  - The coordinator ran real end-to-end sessions itself.
  - The user then ran it with an ACP client in the terminal.
- Skill version: `eff5d87`.
- Corrections: one interrupt before `orchestrate` loaded, during the goldfish and design step. It does not count against this skill.
- O2 pass: "I'll use parallel lanes, each with a builder and a verifier", with the reason.
  The coordinator also held all lanes until a fresh spec re-read had returned, "If it finds another blocker, every lane would build from a spec that's about to change".
- O3 pass: every builder and verifier brief quotes both user messages verbatim.
- O6 pass: each lane had a fresh read-only verifier.
  The extension lane went through verify, then re-verify, then a merge on failing-before tests.

### ed93eda6-85a3-4cc3-ad3a-69fe4e95d584 (Claude Code, 2026-12-07 to 12-08, skills)

- Goal: research papers on skills, with "a subagent per paper".
- Outcome: Met.
  - A synthesis was produced.
  - The next day it was committed as `docs/evaluations/2026-12-08` and integrated on the user's "yes".
- Skill version: `54ce6a1`.
- Corrections: none.
- O2 fail: 12 agents were spawned before any message.
- O3 pass: each brief has "The user's request, verbatim".
- O4 partial: "Each paper was read in full" was relayed although children said they read through a summarising fetch tool.
  The caveat was added only at commit time.
- R6 partial: the scratchpad was wiped overnight, and all 13 files were rebuilt from the child transcripts.

### b2524322-858f-4c2a-851e-abb64e73820e (Claude Code, 2026-12-07, skills)

- Goal: `/orchestrate` research, a rubric, a score for every skill and a gap analysis. The user later added "I delegate this to you, be thogourgh".
- Outcome: Met after 1 correction.
  - The report was saved to `docs/evaluations/2026-12-07`.
  - The correction was "dont' mention project names and replace quotes with descriptions", a privacy point that has nothing to do with this skill.
- Skills: `orchestrate` (`54ce6a1`), `delegate`.
- O2 pass: "parallel lanes in two phases", with the reason, before the first spawn.
- O3 pass: all 10 briefs quote the request and the later addition verbatim.
- O4 pass: the coordinator checked the `.agents/skills` claim and labelled it untested, and dropped an evaluator's false `handoff` finding.

### d69f6d41-96a5-4889-a8b6-25d6198f73c8 (Claude Code, 2026-12-07 to 12-08, P2)

- Goal: `/orchestrate Find opportunities to polish ...`, then "Please address tier 1 findings. orchestrate the fix".
- Outcome: Met.
  - 12 commits on `tier1-fixes`; 64 test binaries pass.
  - It was fast-forwarded to `main` only on the user's request.
- Skill version: `54ce6a1`.
- Corrections: none. The user's "Continue" resumed a session that had ended.
- Phase 1 used five read-only specialist reviewers, each with a single lens.
  - O2 partial: no pattern name or reason before spawning.
  - The coordinator checked the most serious findings against the code itself before ranking them.
- Phase 2 used three lanes, each a builder with a fresh verifier (O2 pass).
  - Verification took 1 to 3 rounds per lane.
  - A cross-lane gap was routed through the coordinator, which chose the approach.
  - O5 partial: there was no interface file, and the merge surfaced a conflict between lanes, fixed in the main thread.

### a85c9d51-e966-4402-91aa-9ab4d4d99ee6 (Claude Code, 2026-12-08, notes)

- Goal: a `second-brain` dreaming session on the AI-engineering notes, ending with "Orchestrate".
- Outcome: Met.
  - The plan was approved with four answers, and the edits were applied.
  - Work content was moved to the work vault on the user's "yes".
- Skills: `second-brain`, `orchestrate` (`787d1af`, today's text).
- Corrections: none. The user's "which work content?" asked for clarification of the plan.
- O2 fail: 4 lanes were spawned with no prior message.
- O3 pass: a shared `BRIEF.md` holds the request verbatim, and each lane is told to read it first.
- O4 pass: the coordinator read the core notes itself "so I can check their reports", and spot-checked three key citations.

### ses_dee5dc09cffePwYt2IKHiuiXe4 (opencode, 2026-11-25): skipped

This session was itself a review of past engineering sessions (`reflect-on-engineering`), and the brief excludes those.
