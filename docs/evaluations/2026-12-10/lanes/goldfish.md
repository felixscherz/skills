# goldfish: session review 2026-12-10

## Scope and coverage

- Assigned: 7 Claude Code sessions, all in `P1`, 2026-12-05 to 2026-12-07.
  There are 4 top-level sessions and 3 child readers.
- Reviewed in full: all 7.
- Also reviewed: `agent-a6ce49093cdc9659f`, the fresh reader started by `34f7b02e`.
  It is not in the lane list, but it is the reader for an assigned parent, so I scored it.
  This makes 4 readers in total.
- Seen but not scored: `agent-a976b33b320cc54fa`, a child of `fdef368f`.
  It read pi docs for the design skill and is not a goldfish reader.
- Skipped: none.
- The later parts of `99b3069c` (orchestrate lanes and dev server, 20:01 onwards) and of `fdef368f` (design, 18:09 onwards) belong to other lanes.
  I read them only where they touched the goldfish loop.
- Skill version: goldfish has one commit, `ae09faf` (2026-12-04).
  Every session loaded that text: the "Base directory" meta messages match it.
  So every finding below is **observed under the current guidance**.
  There is no DESIGN.md.

## Rubric

Common criteria R1 to R6 follow the brief.
The skill-specific criteria come from `skills/goldfish/SKILL.md` (ae09faf).

| # | Criterion | Rule it comes from | Pass / partial / fail |
|---|---|---|---|
| G1 | Purpose settled and stated | "You settle the purpose and the questions … state what you inferred at the top of the report" | Pass: the purpose and questions appear at the top, marked as given or inferred. For documentation, 5 to 10 reader questions. Partial: stated but not marked as inferred, or no questions for documentation. Fail: no purpose. |
| G2 | Fresh context | "When this session wrote the document, discussed it, or read the code it describes, you are not a goldfish: start a subagent … give it only: the path … the purpose and the questions … these instructions". Also "Do not explain the document to it, or tell it what you think is missing." | Pass: the parent reads itself only when it has not touched the document (for example after `/clear`), and uses a subagent otherwise. The subagent prompt holds only the path, the purpose, the questions and the instructions. Partial: the prompt adds the parent's own conclusions or steering. Fail: a self-reading after authoring or discussing the document. |
| G3 | Reading order | "The goldfish works in this order: Restate … Follow the references … Work through the purpose … Check it against reality" | Pass: all four steps are visible, and step 4 has read-only checks against code, specs or installed docs. Partial: step 4 is thin or missing where code exists. |
| G4 | Report shape | "The report": verdict, purpose, restatement, findings labelled blocker/major/nit with kind and fix, design decisions given as options; "does not say" kept apart from "says wrong"; "Then ask which fixes to apply." | Pass: all present, and the report ends by asking which fixes to apply. Partial: one element is missing. |
| G5 | Who decides | "The document is not changed during the reading … only the ones I approve"; "A gap that needs a design decision … is mine to make: name the options, do not pick one." | Pass: no edits before approval, and only approved decisions are written in. Partial: new decisions are made while applying fixes, but disclosed. Fail: undisclosed decisions or edits before approval. |
| G6 | Re-read loop | "Then read again with a new fresh goldfish … Repeat until a reading finds no blocker, or until I stop." | Pass: a new fresh reader runs after every round of fixes, or the user stops the loop. Partial: the re-read is skipped without the user stopping it, but this is disclosed. |
| G7 | Reader findings checked before acting | Lane instruction. SKILL.md states no rule for the coordinator, but "a gap or inaccuracy that the code settles … you may propose the fix for directly" implies the coordinator knows it is settled. | Pass: the parent confirms reader claims against code or specs before it relays them as fact or applies them. Partial: they are checked only while applying. Fail: they are applied unchecked. |

## Scoreboard

Top-level sessions:

| Session | R1 | R2 | R3 | R4 | R5 | R6 | G1 | G2 | G3 | G4 | G5 | G6 | G7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 34f7b02e (12-05) | pass | pass | pass | Met | none | partial: 14-item report, 16 findings in round 2 | pass | partial: prompt steers | partial: no code to check | pass | partial: self-picked claim timing | pass (user moved on) | n.a. (no code); relayed as the reader's claims |
| 99b3069c (12-06) | pass | pass | pass | Met after 1 correction | 1 ("its a bit much") | fail: 17 findings, user overwhelmed | pass | partial: false "cannot be checked" claim put into the prompt | pass | pass | pass (blanket "simplest options") | partial: third re-read skipped, disclosed | partial |
| fdef368f (12-06) | pass | pass | pass | Met (goldfish part) | none | pass | pass | pass (self-read after `/clear`) | partial: shallow code check | pass | pass | n.a. (user moved to design) | n.a. |
| b2b73bfb (12-07) | pass | pass | pass | Met (user stopped after round 3) | 1 ("ignore this for now") | partial: 3 rounds, about 40 findings | pass | partial: reader 3 told not to start subagents | partial for the self-read | pass | partial: own git gateway design | pass | partial (round 2), pass (round 3) |

Child readers:

| Reader | Fresh context | Loaded goldfish itself | G3 order | Step 4 against code or docs | G4 report | Changed nothing |
|---|---|---|---|---|---|---|
| agent-a6ce49093cdc9659f (of 34f7) | pass | no | pass | n.a.: no code; external claims marked as "from my own knowledge" | pass | pass |
| agent-aebff256c12fcd214 (of 99b3) | pass | yes | pass | pass: found pi's installed docs and confirmed or refuted claims there | pass; ends "Which fixes should I apply?" | pass |
| agent-a9dc248b98afe188f (of b2b7) | pass | yes; reasoned about whether to spawn its own subagent | pass | pass: code and specs, 18 calls | pass; ends "Which fixes should I apply?" | pass |
| agent-a2b93f907dea555c4 (of b2b7) | pass | yes | pass | pass: code, specs, and a HEAD request to a referenced URL | pass | pass |

## Findings

Ranked by frequency and cost.

### 1. A round's report is too long for the user to decide on

- **What happened:** reports listed every finding with options, and long lists of decisions came with them.
  - `99b3069c` round 1 had 17 findings, six of them needing a choice. The user replied: "I don't really know how to deal with all these options, its a bit much". They redirected to a smaller scope, and then to "use the simplest options for everything".
  - `b2b73bfb` ran three rounds: 9, then 16, then about 15 findings. Every reading said not ready. The user ended with "Lets ignore this for now and just merge it".
  - `34f7b02e` had 14 items, then 16. The user answered them all, item by item.
- **Frequency:** 2 of 4 sessions show the user giving up on the volume. 3 of 4 had reports of more than 14 findings.
- **Cause:** a skill defect.
  - The report rule lists all findings, with no grouping by what the user must decide.
  - The bar ("no decision the builder has to make") makes every round of vision and architecture docs end "not ready".
  - Each new reader also finds fresh nits, so the loop never converges by itself. In all 4 sessions the user stopped it.
- **Status:** observed under current guidance.
- **Proposed change:** `skills/goldfish/SKILL.md`, "The report".
  - Put the decisions that are mine first, as a short numbered list of choices, each with a recommended option.
  - Group the fixes the code settles into one line I can approve as a batch ("fixes the code settles: 2, 4, 7, 9").
  - Then sharpen "Done": nits never keep the loop going, and after a round of fixes a re-read reports only blockers and majors, unless I ask for everything.
- This sharpens existing rules; it adds no new ones.

### 2. Applying approved fixes, the coordinator settles new design decisions itself, and the next reader flags them

- **What happened:**
  - `34f7b02e`: the agent defined when a binding counts as claimed, and listed it under "Things I decided while writing that you should check". The next fresh reader flagged that rule as a major contradiction (finding 4). The user then had to decide it.
  - `b2b73bfb`, round 1: the agent added work to "Next" that the user had not asked for, filed git push as settled, and said a sandbox's workspaces "start free". The second reader caught two of these ("Caused by my edits").
  - `b2b73bfb`, round 2: the agent designed a git gateway itself. The third reader found that the gateway broke the rule that the binding token never enters the sandbox.
  - In every case the agent disclosed what it had decided.
- **Frequency:** 2 of 4 sessions. In `99b3069c` the user had given a blanket "simplest options", so it does not count there.
- **Cause:** a gap in the skill, plus agent noncompliance.
  - "Apply only the fixes I approve" does not cover a fix whose wording forces a further decision.
  - "name the options, do not pick one" is stated for the reading, not for the fixing.
- **Status:** observed under current guidance.
- **Proposed change:** `SKILL.md` "After the fixes": add one clause.
  - When writing in an approved fix needs a decision I have not made, write it as an open question in the document, or ask. Do not settle it.
  - This sharpens the existing gate. The fresh re-read did catch every one of these, so the loop works as a safety net. But each catch costs a round.

### 3. The coordinator's own beliefs leak into the reader's prompt

- **What happened:**
  - `99b3069c`: the parent's self-read said pi is "a compiled binary with no docs installed alongside it". The parent then told the reader that pi's RPC claims "cannot be checked locally; list them as unverifiable". The reader ignored this, found the docs under `~/.pi/agent/install/…/docs`, and confirmed or refuted six claims. One of them was a major inaccuracy about AGENTS.md loading from parent directories.
  - `34f7b02e`: the prompt added "Pay particular attention to internal consistency between sections".
  - `b2b73bfb`, reader 3: the prompt carried a definition of the user's new framing ("a workspace is files mounted into a sandbox; the sandbox is a detail").
- **Frequency:**
  - 3 of 4 reader prompts added something beyond the path, the purpose, the questions and the instructions.
  - 1 of 4 added something false that could have suppressed a finding.
- **Cause:** agent noncompliance with "Do not explain the document to it". The rule is clear, but it is phrased about the document. "Which claims can be checked" is about the environment, and the agent did not treat it as covered.
- **Status:** observed under current guidance.
- **Proposed change:** `SKILL.md` "The reading": widen the sentence to "Do not explain the document to it, tell it what you think is missing, or what it can or cannot check." This is low cost.

### 4. Readers load the goldfish skill and get the coordinator's gates

- **What happened:**
  - 3 of 4 readers (`agent-aebff256…`, `agent-a9dc248b…`, `agent-a2b93f90…`) loaded `goldfish` themselves.
  - One reasoned about whether it was "a valid goldfish" or should start its own subagent.
  - Two ended "Which fixes should I apply?", which is addressed to a parent that cannot answer as the user.
  - After the first such reply, the parent added "Do the reading yourself; do not start subagents" to the next prompt (`b2b73bfb`, reader 3).
- **Cause:** a minor skill defect. "The reading" is written for the coordinator, and a reader that loads the skill has no line telling it that it is the reader.
- **Status:** observed. The cost was small: no reader spawned a subagent or edited anything.
- **Proposed change:** in the instructions the subagent gets ("read the document and what it references, nothing from this conversation, change nothing, and do not soften findings"), add: "you are the reader: do the reading yourself, and end with the report."
- Loading the skill also helped: the readers followed the four steps and the report shape exactly. Do not try to prevent the load.

### 5. The parent relays reader findings as settled before checking them

- **What happened:**
  - `b2b73bfb`, round 2: the parent called the reader's inaccuracies "each settled by the specs and code, so I can fix them directly" with no tool call in between. It checked with grep only later, while applying. None turned out wrong.
  - `b2b73bfb`, round 3: the parent checked the blocker against `pi-agent.md` before reporting ("I checked both against `pi-agent.md` and they hold").
  - `99b3069c`: the parent re-read the spec lines before editing.
  - `34f7b02e`: external ACP claims were relayed as "according to the reviewer".
- **Frequency:** 1 of 6 reader reports relayed unchecked. In 0 of 6 did the parent act on a wrong claim.
- **Cause:** thin evidence. SKILL.md has no rule for the coordinator's check, and none seems needed yet.
- **Status:** still possible.
- **Proposed change:** none for now. The 2026-12-07 rule elsewhere ("read subagent reports as claims", commit 787d1af) already covers it, if it is loaded.

### 6. The self-reading after `/clear` is allowed, but shallower than a subagent's

- **What happened:**
  - All 4 sessions began with the parent reading itself after `/clear`, as the skill permits, and said so ("I did the reading myself … this session had not touched them").
  - These self-reads took about 1 to 2 minutes with 5 to 10 tool calls. The subagent readers took 2 to 3 minutes with 15 to 18 calls.
  - In 2 sessions the fresh reader then found inaccuracies the self-read had missed:
    - `99b3069c`: pi's docs were available after all.
    - `b2b73bfb`: the parent's own words were "The fresh reader caught several wrong statements the first reading missed", such as TLS on the ingress and the binding in `_meta`.
- **Cause:** thin evidence. The documents changed between readings, so the comparison is not clean.
- **Status:** unknown.
- **Proposed change:** none yet. If it recurs, consider always using a subagent for the first reading too. That also keeps the reading out of the context that will later apply fixes. This is a direction question: ask before changing it.

## What works

- **Fresh readers are genuinely fresh and useful.**
  - All 4 readers started from the paths and the purpose only, changed nothing, and checked claims against code, specs, or installed docs.
  - Several of their findings were inaccuracies the code settles: TLS, `_meta`, the token rule, AGENTS.md loading.
  - Each re-read caught regressions the coordinator's own edits had introduced. This is the skill's core idea working as designed.
- **Purpose inference is good.**
  - Every report opened with an inferred, correctable purpose.
  - The agents adapted the spec bar sensibly to vision and architecture documents, for example "enough to build the walking skeleton" and "enough to design Next".
  - For documentation they wrote 5 to 10 reader questions, with an answer table.
- **The "does not say" and "says wrong" split, and options for decisions, were kept in every report.** This made the user's replies short ("B1 -> a …").
- **No edit was made before approval, in any session.**
  - A skipped re-read was disclosed (`99b3069c`).
  - Fixes that were not approved were listed as not applied (`34f7b02e`).
- **Routing was right in all 4 sessions.** It was user-invoked `/goldfish` each time, on vision and architecture docs.

## Session notes

### 34f7b02e-f6ad-4df0-82e7-cf13604cd840

- **Context:** Claude Code, 2026-12-05, `P1`, top-level.
- **Goal:** `/goldfish` "review the vision and architecture we have so far".
- **Version:** ae09faf, from the loaded text.
- **Outcome: Met.**
  - The self-read after `/clear` gave verdicts: architecture not ready; vision 6 of 7 questions answered.
  - The user answered B1 to N5. The agent applied the answers, and a fresh reader (`agent-a6ce…`) re-read.
  - The user answered again. The agent applied those answers and wrote the open questions down, as asked.
  - The user ended the loop to do design work.
- **Corrections:** none.
- **Skill compliance:**
  - G1: purpose stated and marked "inferred, correct me".
  - G2: the prompt was clean apart from one steering line.
  - G5: the agent settled the binding claim timing itself. It disclosed this, and the next reader flagged it as a contradiction (finding 2).
  - G6: the re-read happened after the fixes.
  - The reader marked ACP claims "from my own knowledge", and the parent relayed them as the reviewer's.
- **Friction:** none.

### agent-a6ce49093cdc9659f

- **Context:** child of `34f7b02e`, 2026-12-05.
- **Behaviour:**
  - It ran one `cat` of both docs plus a file list. There was no code to check.
  - It gave a full report: restatement, references, 16 findings with severity, kind and fix.
  - It did not load the skill, changed nothing, and asked no fixes question.

### 99b3069c-04f2-4ac6-89a1-42c2ecda085d

- **Context:** Claude Code, 2026-12-06, `P1`, top-level.
- **Goal:** `/goldfish` "review the new vision/sepc" (the pi-agent spec).
- **Version:** ae09faf.
- **Skills loaded:** goldfish, design, orchestrate.
- **Outcome: Met after 1 correction.**
  - The self-read checked against code and pi's CLI. It returned 17 findings and asked which fixes to apply.
  - The user said "its a bit much", started to narrow scope (design was loaded, then interrupted), and then said "use the simplest options for everything".
  - The agent applied the fixes, and a fresh reader (`agent-aebff…`) re-read: one blocker and about ten majors.
  - The agent applied the simplest options again. It skipped a third re-read and disclosed this ("since you wanted to get to building"). Then it moved to `/orchestrate`.
- **Correction:** "its a bit much", caused by the report's volume (finding 1).
- **Skill compliance:**
  - G2 partial: the parent's false claim that pi's docs were not installed went into the reader prompt (finding 3).
  - G7 partial: the parent re-read spec lines before editing.
- **Friction:** a usage-limit pause later, in the orchestrate part. Not goldfish.

### agent-aebff256c12fcd214

- **Context:** child of `99b3069c`, 2026-12-06.
- **Behaviour:**
  - It loaded goldfish and read the spec, related specs, and code.
  - It overrode the prompt's "cannot be checked locally" by finding pi's installed docs, and checked claims there.
  - It gave 15 findings: blocker 1 was a contradiction with the spec's own normative rule.
  - It kept the unverified claims apart, changed nothing, and ended "Which fixes should I apply?"

### fdef368f-59aa-44e9-8cd9-af2c7ae78a52

- **Context:** Claude Code, 2026-12-06, `P1`, top-level.
- **Goal:** `/goldfish` "reveiw teh vision and docs and see if we can continue".
- **Version:** ae09faf.
- **Skills loaded:** goldfish, then design.
- **Outcome: Met** for the goldfish part.
  - The self-read after `/clear` inferred the purpose "could a fresh agent pick up the next piece of work", with 5 questions.
  - It found 2 blockers, 5 majors and 2 nits, with an answer table, and asked which fixes to apply.
  - The user concluded "we need to run more design sessions" and moved to design, which wrote `pi-agent.md`. That spec is the document `99b3069c` read next.
- **Corrections:** none.
- **G3 partial:** the code check was a handful of greps ("nothing that's simply wrong about the code"), and no claims were listed as checked.

### b2b73bfb-7125-451f-9829-dd56a8689663

- **Context:** Claude Code, 2026-12-07, `P1`, top-level.
- **Goal:** `/goldfish` "the architecture and vision. I want P1 to be a platform to run agents connected to sandboxes."
- **Version:** ae09faf.
- **Outcome: Met.** The user stopped the loop after round 3.
  - **Round 1:** a self-read after `/clear` returned 9 findings. It listed "Checked against the code" and asked which fixes to apply. The user answered all 9, and the agent applied them.
  - **Round 2:** a fresh reader (`agent-a9dc…`) found new inaccuracies, two of them caused by the parent's edits. The user approved the fixes and reframed the model around workspaces. The agent applied this and designed a git gateway itself.
  - **Round 3:** a fresh reader (`agent-a2b9…`) found one blocker that predated the edits, and that the gateway broke a token rule. The user said "ignore this for now and just merge it". The agent committed and fast-forwarded local `main` on request.
- **Corrections:** "ignore this for now", which is loop fatigue (finding 1).
- **Skill compliance:**
  - G5 partial (finding 2).
  - G7: partial in round 2 (relayed before checking), pass in round 3.
  - The agent added "do not start subagents" to the round-3 prompt after reader 2's self-talk (finding 4).

### agent-a9dc248b98afe188f

- **Context:** child of `b2b73bfb`, round 2, 2026-12-07.
- **Behaviour:**
  - It loaded goldfish and noted "I was a valid goldfish".
  - It read all specs and checked TLS, `_meta`, tokens and env against `src/`.
  - It answered the 8 questions with sources and kept "does not say" apart from "says wrong".
  - It changed nothing and ended "Which fixes should I apply?"

### agent-a2b93f907dea555c4

- **Context:** child of `b2b73bfb`, round 3, 2026-12-07.
- **Behaviour:**
  - It loaded goldfish, read all specs and code, and ran a read-only HEAD request against a referenced external URL.
  - It answered 10 questions.
  - It found that the parent's git gateway contradicted the binding-token rule, and that the "no tool call on the harness host" claim was false against `pi-agent.md`.
  - It changed nothing.
