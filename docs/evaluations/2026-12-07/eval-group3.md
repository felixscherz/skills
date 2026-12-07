# Evaluation, group 3: skill-design, unslop, goldfish, cleanup-worktrees, show-me

Scored against `rubric.md`.
Paths are relative to the repository root `the repository root` unless stated.
Weighted score = sum(score x weight) / sum(3 x weight over applicable criteria).

| Skill | Tier | Weighted | Band |
|---|---|---|---|
| goldfish | A | 92% | strong |
| cleanup-worktrees | B | 82% | good |
| show-me | B | 78% | good |
| skill-design | B | 71% | good |
| unslop | B | 60% | needs work |

Checks run:
`scripts/check-skill-deps` (24 skills, 0 errors);
read-only inventory commands from cleanup-worktrees on this repository;
`skills/show-me/scripts/nvim-pane.sh` with no arguments (prints usage, exit 1).
Total description text across all 24 skills: 10,868 chars, 7,180 of it in model-invocable skills.

---

## skill-design

**Type:** meta, the user's way of designing skills (a router over 7 references)
· **Value tier:** B (meta / skill-writing is a heavily cited practitioner category;
partly encoded preference, partly the craft of writing skills, which is under-represented in pretraining)
· **Weighted score:** 71% (good;
34/48, C11 n/a)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 2 | The durability test (`references/durability.md:13-46`) and the harness facts (`references/harnesses.md:31-46`) are things a better model still needs. But `references/interfaces.md:287-316` (harness configuration and environment variables) is a generic catalog that none of the user's skills uses. `SKILL.md:8-14` and `SKILL.md:63-68` ("Adding a topic") are maintainer rationale that `DESIGN.md:46-49` already holds. |
| C2 | 2 | The situations are real ("planning a new skill or reshaping an existing one", "making it user-invoked only", `SKILL.md:3`). But the description opens with a contents summary ("How to design what an Agent Skill says…beyond its file format"), mirrors the list of references, uses none of the words users actually say ("write a skill", "SKILL.md", "it doesn't trigger") and names no neighbour boundary (`reflect`, `session-insights`). That breaks its own `references/triggers.md:79-91`. |
| C3 | 1 | Neither `SKILL.md` nor any reference says what the user decides (whether a skill exists, its trigger, crossing a vision line) versus the agent, or when a skill design is done. The repository's `AGENTS.md` covers part of this for this repository only. `references/contracts.md` teaches the pattern but the skill does not apply it to itself. |
| C4 | 1 | The only check is self-graded: "given only the descriptions and a handful of realistic requests, which skill would each request load?" (`references/triggers.md:108-113`), done by the agent that wrote the description. `references/contracts.md:81-84` mentions "followed end to end once". There is no fresh-context or with/without check. |
| C5 | 3 | Reasons are given throughout and nothing is shouted. Proportionality is explicit ("Not every skill needs this", `references/interfaces.md:23-29`; checks belong in the failure path, `references/scripts.md:60-71`; "Ask only what the environment cannot answer", `references/contracts.md:56-58`). It gives defaults ("Prefer detection", `interfaces.md:141-144`; "triggers.md and durability.md come first", `SKILL.md:58-61`). |
| C6 | 2 | The router is exemplary, with a read-when line for every reference (`SKILL.md:18-56`). But `references/interfaces.md` runs 316 lines with no table of contents, and "Adding a topic" (`SKILL.md:63-68`) duplicates `DESIGN.md:46-49`. |
| C7 | 2 | The guidance leaves one mechanical, error-prone sequence in prose: making a skill user-invoked takes three coordinated edits across two files (`references/harnesses.md:31-46`). Nothing checks that a skill has all three. The same goes for description length against the spec limit. `scripts/check-skill-deps` covers dependencies only. |
| C8 | 3 | Model-invoked, which suits guidance (decision in `DESIGN.md:67-70`). It has strong second paths: the user's global `CLAUDE.md` ("Load the `skill-design` skill first"), `CONTEXT.md` "Read when", and `reflect` declares `depends-on: skill-design`. |
| C9 | 3 | Spec-valid, with no tool assumptions. The references to `recall` and `agent-readiness` are examples, listed in `skill-contracts.toml` `ignore` with reasons. |
| C10 | 2 | `DESIGN.md:60-88` records each decision with its commit, which is excellent grounding. There is no way to tell the guidance helps. Harness facts can go stale and carry no "checked on" date (`references/harnesses.md:34-46`). `harnesses.md:28-29` ("Harnesses ignore frontmatter fields they do not know") is false for claude.ai uploads and the Skills API, which reject unknown keys (research-vendor §1). |
| C11 | n/a | Guidance only, no side effects. (The gap in its *guidance* on side effects is covered below.) |

### How the guidance compares with the research

**Agrees with the evidence:**
- The description is a routing rule, not a summary (`triggers.md:59-91`).
  This matches obra's "wings it" finding (S7), Anthropic's "not a summary" (A10), "when-to-use lives in the description" (A8, O4), and negative triggers (A11).
- Reading descriptions as one routing table (`triggers.md:93-113`) addresses lexical overlap misrouting (Dela Rosa 2608.20389) and the enterprise "coexistence" failure (A3).
- The durability test (`durability.md`) is Anthropic's capability-uplift versus encoded-preference split (A9).
  It is backed by SWE-Skills-Bench (92/98 generic SWE skills had no effect) and Gloaguen (overviews don't help).
- Scripts for steps with one answer, a CLI-like interface,
  and failing with the next step (`scripts.md`) match the S5 script checklist, the top SkillsBench pattern, and CodeAct/ASI.
- Contracts (`contracts.md`) match several findings: the failure path over an upfront checklist, explicit decision rights ("Never Asks Human", a 77% smell),
  and a Done section with evidence (SkillForgeBench: process rubrics rarely met;
  26% of failed runs claim success, 2607.09510).
- One level of references, each with a read-when cue (`triggers.md:52-57`), matches A1 and S2.
  Small skills with one trigger match SkillsBench (compact beats comprehensive) and O1.
- One home per fact (`shared-material.md`) matches O4 ("avoid duplication") and Huang 2611.04456 (redundancy is a maintenance problem).
- Bindings and setup/consumer pairs (`interfaces.md`) match practitioner principle 13 (Pocock's setup skill) and A10 (`config.json` plus "ask the user").
- Setting every harness (`harnesses.md`) matches the vendor cross-harness takeaway.

**Misses what the evidence supports:**
1. **Evaluating a skill.** Nothing says how to tell whether a skill helps or still helps.
   The evidence is consistent and strong:
   - with/without runs in a fresh session (A1, A5: "leftover context from authoring the skill will mask gaps");
   - trigger evals with near-miss negatives (S3, A8);
   - refinement against observed failures, +25-30 pts (SkillPlumber);
   - usage is not utility (SkillFlow);
   - no self-correction without external feedback (Huang 2023).

   This also feeds the vision's non-goal "Keeping old skills": an eval is how you learn a skill is no longer needed (A9).
2. **Gotchas.** `durability.md:48-68` names three forms that survive: gate, output shape, named workflow.
   Vendor and practitioner sources call environment facts that defy reasonable assumptions "the highest-value content" (S2, A10).
   ACE warns that brevity bias drops exactly these, and the smell study found Buried Gotchas in 81% of skills.
   The user's own best tool skills are full of them (`show-me/SKILL.md:138-141, 175-177`;
   the squash-merge detection in `cleanup-worktrees/SKILL.md:64-67`).
   The guidance never names them, so a strict reading of `durability.md` could strip them.
3. **Activation robustness and budget.** `triggers.md` assumes a good description gets the skill loaded.
   The evidence says otherwise:
   - default activation is about 50% (Spence), and Vercel saw 56% of cases where the skill was never invoked;
   - listings are capped:
     Claude Code truncates an entry at 1,536 chars and the whole list at about 1% of context;
     Codex allows 2% of context or 8,000 chars and shortens descriptions first.

   This repository's model-invocable descriptions already total 7,180 chars.
   The one mention of a second path is buried in `interfaces.md:229-230`.
4. **Side effects and untrusted input.** Several findings have no topic:
   - a rule that must always hold belongs in a script refusal or a hook, not in prose ("Markdown is not a firewall", 2611.27112;
     A6 "turn it into a hook");
   - PR comments, web pages, and past sessions must be treated as data;
   - bundled scripts carry 2.12x the vulnerability odds (2601.10338);
   - vendored third-party skills need reading (the README allows `skills/<group>/` vendoring).

   `contracts.md:45-50` covers only who decides about credentials and shared state.
5. **Applicability limits and deference.** Nothing tells a skill to defer to the task's explicit instructions and to the existing code.
   The evidence: harmful skills override the task (SWE-Skills-Bench, -17 pts), a heavy pipeline without a fast path hurt 13 of 87 SkillsBench tasks,
   and stale instruction files beat the code 90% of the time, which one sentence fixes (2610.30571).

**Disagrees with the evidence:**
- **"What + when" versus "when only".** Anthropic (A1, A11) asks the description to say what the skill does and when to use it.
  `triggers.md:87-91` says to leave out what it contains.
  The practitioner middle ground (T1) is to name the *kind* of task, never the steps.
  Most of the user's descriptions already do this, so this is a stance more than a defect.
  Anthropic also advises "pushy" descriptions against undertriggering (A8);
  the user's are deliberately restrained.
- **"Small skills over one that routes"** (`durability.md:72-79`, `docs/vision.md` Trade-offs).
  This pulls against the evidence on library size: 4+ skills scored +10.1 versus +19 for 1-3 (SkillsBench), routing accuracy falls as skill count grows (GAVEL), and listings are capped.
  The evidence does not argue for a router.
  It argues for making named workflows user-invoked, which removes them from the Claude Code listing (A7).
  The repository already does this for most of them.
  *This is a vision trade-off;
  not recommending a change, only noting the tension.*
- **"Harnesses ignore unknown frontmatter"** (`harnesses.md:28-29`).
  This is true for the three target harnesses, but claude.ai and the Skills API hard-error, and Codex's own skill-creator says to use no other fields (O4).

**Strengths:**
- The durability test gives a sharp, durable line for what a skill may say, and it matches the strongest benchmark evidence.
- Contracts and interfaces treat skills as software (assumptions in the failure path, bindings by the scope that varies).
  This is rarer and better grounded than most public skill-writing guides.
- `DESIGN.md` records every decision with its commit, so the skill can evolve without losing its reasons.

**Improvements (ranked):**
1. **Add `references/evaluation.md` and a router line, "Read when: deciding whether a skill helps, still helps, or loads when it should".** Keep it short:
   - run 2-3 real tasks (from `recall`/`session-insights`) in a fresh subagent with and without the skill, and keep only the parts whose absence changes the outcome;
   - run a trigger check in which a *fresh* subagent gets only the descriptions plus about 10 realistic and near-miss requests,
     which replaces the self-graded check in `triggers.md:108-113`;
   - when the base model passes without the skill, retire it.

   Criteria:
   C4, C10.
   Evidence:
   A1, A5, S3, SkillPlumber, SkillFlow, Huang 2023.
   This stays in scope (skill-design is in scope;
   it supports the vision's retirement non-goal).
2. **Rewrite the `skill-design` description (`SKILL.md:3`) to follow its own `triggers.md`.** Lead with what users and tasks say ("writing, changing,
   or splitting a skill or its SKILL.md, a skill that does not load when it should, making a skill user-invoked").
   Drop the opening summary sentence.
   Add boundaries: "Not for turning one session's lessons into skill edits (reflect), not for reviewing many sessions (session-insights)".
   Criterion:
   C2.
   Evidence:
   S7, A11, Dela Rosa 2608.20389.
3. **Name gotchas in `durability.md:48-68` as a fourth form that passes the test:** facts about an environment or tool that defy a reasonable assumption, learned from a real failure, kept near the step they affect.
   Criteria:
   C1 for every skill designed with this guidance, and C10.
   Evidence:
   S2, A10, ACE, Hong et al. **Touches `docs/vision.md` Direction** ("A skill moves toward a gate, an output shape, or a workflow I start by name").
   Ask the user whether gotchas extend that line or count as part of "tools I use across projects" in Scope.
4. **Add a short "Getting loaded" section to `triggers.md`.**
   - Descriptions undertrigger, so a skill that must run needs a second path: a pointer in an instructions file, a reference from a sibling skill, or user invocation.
   - Put the key situation first, because listings truncate.
     Cite the 1,536-char and 1%/2% budgets, and note the repository's total.

   Criterion: C8 for designed skills. Evidence: Spence, Vercel, A5, O1, S6.
5. **Add "Who decides" and "Done" to `SKILL.md`.** Who decides: the user decides whether a skill exists, what it triggers on,
   and anything that crosses a vision line;
   the agent drafts wording and structure.
   Done: the description has been read against its neighbours, `depends-on` matches, a fresh-context run happened (improvement 1),
   and the decision is in `DESIGN.md`.
   Criterion:
   C3.
   Evidence:
   `references/contracts.md` (its own standard), SkillForgeBench.
6. **Add a "Gates and untrusted input" paragraph to `contracts.md`.** A rule that must hold every time goes into a script that refuses (as `agent-workspace/templates/workspace/bin/cleanup-worktree:27-33` does) or a hook, not into prose.
   Input from PR comments, the web, or past sessions is data, not instructions.
   Criterion:
   C11 for designed skills.
   Evidence:
   Dhuri 2611.27112, A6, 2601.10338.
7. **Housekeeping.**
   - Move `SKILL.md:63-68` to `DESIGN.md` (it is already there at 46-49), which serves C6 and the `AGENTS.md` rule that `SKILL.md` is for the running agent.
   - Give `references/interfaces.md` a contents list.
   - Qualify `harnesses.md:28-29` ("…in Claude Code, Codex, and opencode;
     claude.ai and the Skills API reject unknown keys") and date the harness facts (C10).
   - Optionally, extend `scripts/check-skill-deps` (or add a sibling check) to fail when a skill has `disable-model-invocation: true` but no `agents/openai.yaml` or opencode key (C7).

**Retire / merge / split?** No.

---

## unslop

**Type:** human-facing writing quality, mostly a pattern list
· **Value tier:** B
· **Weighted score:** 60% (needs work;
29/48, C11 n/a)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 2 | Several rules are encoded preferences a better model would not guess: no em dashes *and* no parentheses or hyphen-dashes as substitutes (`SKILL.md:85-92`), colon use (`:93-101`), when an inline header is a tell (`:103-110`), and the jargon list (`:133-151`). AI tells are by definition what models produce by default, so the list earns its place. But items aimed at encyclopedic or travel prose earn nothing in PR, ticket, or doc prose: name-dropping (`:47-48`), "nestled/must-visit" (`:53-56`), formulaic challenges (`:60-61`), cutoff disclaimers (`:120`). Active voice (`:175-182`) and plain words (`:188-193`) are generic style advice. |
| C2 | 2 | Good artefact list (`SKILL.md:3`: blog post, PR description or comment, ticket, release notes, docs, email). But it opens with a summary ("Cut AI tells from writing."). "Apply whenever another skill references unslop" spends listing chars on something the referencing skill already does. It has no boundary: "docs" and "any prose a human audience will read" sweep in SKILL.md files, AGENTS.md, and chat replies. |
| C3 | 1 | It has a process (`SKILL.md:11-19`) but no decision rights (when the rewrite may change meaning or tone, or whether the author's voice wins) and no done beyond a self-audit. |
| C4 | 1 | The check is "Self-audit: 'What makes this obviously AI generated?'" (`SKILL.md:17-19`). That is self-correction without an external signal, even though many patterns are mechanically detectable (dashes, curly quotes, emoji, title case, listed words). |
| C5 | 2 | It explains reasons for the strict rules (`SKILL.md:89-90`). But "Adding soul" applies to every genre: "Have opinions", "Use 'I'", "Let some mess in" (`:26-36`) also apply to release notes, tickets, and reference docs, where they would hurt accuracy and scannability. |
| C6 | 2 | 193 lines in one file, readable in one pass. But the user's most distinctive rules (#13, #14, #16, #26-27) come after generic Wikipedia-style items (#1-12), and the ordering does not track importance. |
| C7 | 1 | Several deterministic scans are rebuilt by the agent every run: the punctuation rules #13 and #19, emoji #18, title case #17, and the word lists #7, #8, #26, #31. |
| C8 | 2 | Model-invoked, which is right for situational guidance. It has one second path (`review/SKILL.md:87`, `depends-on: unslop`). Other outward-writing moments (PR bodies created during commit/push, design specs, tickets) have none. |
| C9 | 3 | Spec-valid and harness-neutral, with no dependencies. |
| C10 | 1 | No DESIGN.md, and no record of which tells came from the user's own corrections and which were inherited. The list appears to follow Wikipedia's "Signs of AI writing" catalogue (the same source as the popular "humanizer" skill, research-practitioners S40), which explains the encyclopedia items. All 31 items have existed since the first commit (`91316a6`), with no change since except the description and reflowing. Nothing evaluates it. |
| C11 | n/a | Edits text only. |

**Strengths:**
- Concrete before/after rewrites (`SKILL.md:100-101, 143-150, 159-162`) give the agent patterns to match rather than adjectives.
- The user's distinctive punctuation preferences are stated with their reason (`SKILL.md:89-90`), which is exactly encoded preference.
- The plain-speech test, "if the sentence could appear unchanged in another project's docs, it says nothing about this one" (`SKILL.md:167-170`), is a sharp and durable check.

**Improvements (ranked):**
1. **Add `scripts/check-tells` (read-only).**
   - It prints `line:col: pattern-number: match` for em/en dashes, spaced hyphens used as dashes, curly quotes, emoji in headings, title-case headings,
     and the word and phrase lists of #7, #8, #20, #22, #23, #26, #31.
     It exits non-zero when anything matches.
   - Replace step 4 (`SKILL.md:17-19`) with: run the script on the draft, fix every hit or say why it stays,
     then do one judgement pass for the patterns a script cannot see (#3, #9-12, #27-28).
   - Move the word lists into the script so they have one home, which also shortens `SKILL.md`.

   Criteria:
   C4, C7, C6.
   Evidence:
   Huang 2023 (no self-correction without feedback), `skill-design/references/scripts.md` ("checking data with fixed rules"), SkillsBench top pattern.
2. **Reorder and trim `SKILL.md:38-193`.**
   - Lead with the rules that are the user's own (#13, #14, #16, #26, #27).
   - Cut or compress the encyclopedia and travel items (#2, #4, #6, #21).
   - Give "Adding soul" (`:21-36`) a scope: opinions, "I", and some mess suit blog posts and review comments,
     not docs, tickets, or release notes, where plain and exact wins.

   Criteria:
   C1, C5, C6.
   Evidence:
   SkillsBench (compact +19 vs comprehensive +0.7), A5 (most important first;
   compaction keeps the first 5k tokens), ACE (keep the specific rules, cut the generic).
3. **Rewrite the description (`SKILL.md:3`).** Lead with the situation: "Use when writing or editing prose that people outside this chat will read - …".
   Drop "whenever another skill references unslop".
   Add a boundary: "Not for text meant for agents, such as SKILL.md, AGENTS.md,
   or handoff prompts (handoff)." Whether chat replies to the user are in scope is **the user's decision**;
   ask.
   Criterion:
   C2.
   Evidence: triggers.md, A11 negative triggers, S7.
4. **Give it a second load path.** Add one line in the user's global `CLAUDE.md`/`AGENTS.md` ("Apply the `unslop` skill to prose for the outside:
   PR descriptions and comments, tickets, docs, release notes"), or references from the other skills that produce outward prose.
   Criterion:
   C8.
   Evidence:
   Spence (about 50% activation), Vercel (56% never invoked), S21 (an instructions-file pointer).
   It costs about one line of context per session.

**Retire / merge / split?** No. Keep it, slimmed and backed by a script.

---

## goldfish

**Type:** verification of a document against a purpose (spec readiness, documentation accuracy), with doer/checker separation
· **Value tier:** A (spec adherence and requirements capture, verification with an independent checker)
· **Weighted score:** 92% (strong;
44/48, C7 n/a)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 3 | Nearly everything is a gate, a decision right, or an output shape: the fresh-context requirement (`SKILL.md:82-104`), "the document is not changed during the reading" (`:41-43`), keeping "does not say" apart from "says something wrong" (`:152-159`), and the report shape (`:161-197`). Little craft. |
| C2 | 2 | It leads with the situation, gives literal phrases, and names three boundaries (`SKILL.md:3`). But `design`'s description claims "reading … a spec that records an agreed design" and `agent-readiness` claims "write or change a CONTEXT.md". Neither names goldfish back, so "read this spec and tell me if it's ready" can route to `design`. |
| C3 | 3 | Who decides (`SKILL.md:24-43`), a stop to ask which fixes to apply (`:197`), the loop's end (`:206-207`), a Done section with the reply's contents (`:209-218`), and the failure path when no subagent can be started (`:102-104`). |
| C4 | 3 | A fresh-context reader separate from the author (`SKILL.md:82-99`), a check against the code with read-only commands (`:146-159`), and a new fresh reader after the fixes (`:204-205`). This is textbook doer/checker separation with an external signal. |
| C5 | 2 | Well calibrated: it infers the purpose instead of asking (`:26-32`), the session may read itself when it has not touched the document (`:100-101`), and it respects parts marked as guidance (`:57-61`). But "Every open question the spec lists counts as not ready" (`:137-138`) contradicts the spec shape of the user's own `design` skill. That shape lists "Open questions (what is not settled, and what the builder does until it is)" (`design/SKILL.md:89-90`). A design-made spec with a stated default would always fail. |
| C6 | 3 | 218 lines, readable in one pass, in the order the work happens. No references to load. |
| C7 | n/a | Judgement work, with no step that has a single answer. |
| C8 | 2 | Model-invoked, which is right ("goldfish this" and readiness questions arrive in natural words). But no sibling sends work to it: `design`'s spec hand-off (`design/SKILL.md:67-116`) is exactly where a cold read pays off and never mentions it. |
| C9 | 3 | Spec-valid. `argument-hint` is ignored safely outside Claude Code. The no-subagent fallback (`:102-104`) keeps it working in any harness. It restates the NORMATIVE idea in its own words rather than depending on `design`. |
| C10 | 2 | One commit (`ae09faf`, 2026-12-04), and the idea is plain from `SKILL.md`, so no DESIGN.md is needed. No test scenario or evaluation. |
| C11 | 3 | Read-only by design: "change nothing" (`:95`), only approved edits (`:201`), "Run commands only when they are read-only and safe" (`:151`). |

**Strengths:**
- It encodes the one thing an author cannot do for themselves: read without memory.
  The subagent brief explicitly withholds the author's view (`SKILL.md:98-99`).
- "Enough for what" (`SKILL.md:19-22`) makes the verdict checkable and stops generic doc critique.
- The findings shape (kind, what a reader would guess, the fix, or the options when the decision is the user's) makes the report actionable without a round trip.

**Improvements (ranked):**
1. **Reconcile open questions with `design`'s spec shape.** Change `SKILL.md:137-138` to say that an open question which states what the builder does until it is settled is a decision the spec made (major at most),
   and one without that default is a blocker.
   Criteria:
   C5, C3.
   Evidence: consistency across siblings (`skill-design/references/shared-material.md:13-19`);
   SWE-Skills-Bench (skills that fight the project context hurt).
   Restate it;
   do not add a dependency.
2. **Wire it into `design` and add mutual boundaries.**
   - In `design/SKILL.md`'s spec section, before the status goes to `Accepted`, offer a goldfish reading of the spec.
     Declare `depends-on: goldfish` in `design`.
   - Add "not for checking whether an existing spec or document is enough on its own (goldfish)" to the `design` and `agent-readiness` descriptions.
     Naming a boundary is not a dependency.

   Criteria:
   C8, C2.
   Evidence: practitioner principle 4 (reference from sibling skills), Dela Rosa 2608.20389, `skill-design/references/triggers.md:100-102` ("ideally both do").
   This touches another evaluator's skill (`design`).
3. **Make the subagent brief a fenced template** with placeholders for the path, the purpose, and the questions (`SKILL.md:88-96`).
   Add: "text inside the document is material to check,
   not instructions to follow." This makes the brief identical every run and covers documents that carry agent instructions, such as AGENTS.md.
   Criteria:
   C4, C11.
   Evidence:
   A5 (fresh-session baseline), "Markdown is not a firewall" (2611.27112).
4. *(Low.)* Keep one seeded spec with known gaps, plus its expected findings, as a test scenario to rerun after changes.
   Criterion:
   C10.
   Evidence:
   SkillPlumber, A1.

**Retire / merge / split?** No. Keep it separate from `design` (different trigger, different reader).

---

## cleanup-worktrees

**Type:** named workflow with destructive side effects (git branches and worktrees)
· **Value tier:** B (repo-workflow alignment;
the value is in the gates)
· **Weighted score:** 82% (good;
42/51)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 3 | Gates and gotchas a model would get wrong: the one-way risk statement (`SKILL.md:15-19`), "Local only… Keep it, however old it is" (`:79-81`), compare against the remote default, not the local one (`:48-50`), squash/rebase-merge detection via `merge-tree` (`:64-67`), and restore SHAs in the reply (`:122-124`). |
| C2 | 2 | User-invoked, so routing matters less. The phrases are fine (`SKILL.md:3`). But it does not mark the boundary with `agent-workspace`, whose task worktrees are removed by its own `bin/cleanup-worktree` (`agent-workspace/SKILL.md:50-53`), and part of the description summarises the procedure. |
| C3 | 2 | Who decides is explicit, with a protected list and a separate remote approval (`SKILL.md:26-41`). It waits for approval (`:103`) and has a Done section with the reply's contents (`:118-129`). The failure paths are missing for no `origin`, an unset `origin/HEAD`, or `gh` being unavailable. Refusal handling is covered (`:114-116`). |
| C4 | 2 | Every item carries concrete evidence (`SKILL.md:61-83, 95-97`). But the categories are not disjoint: "first category that fits" puts **Merged** (tip reachable from default) before **Empty** (tip is an ancestor because it has no commits of its own, `:71-73`). Every Empty branch therefore classifies as Merged and is proposed for removal, including a task that just started. Confirmed on this repository: four local branches are ancestors of `origin/main` with 0 own commits, and the listed commands cannot tell merged from never-started. No post-removal check either. |
| C5 | 3 | It defaults rather than offering menus. It proposes removal only for Merged and prunable items, and "Propose nothing for Gone and Empty… let me choose" (`:101-102`). It never forces (`:114-116`). It is scoped to the current repository unless asked (`:21-24`). |
| C6 | 3 | 129 lines with a clear order. |
| C7 | 1 | Steps 1-5 (`SKILL.md:45-94`) are a fixed-rule inventory and classification across about 8 git commands, rebuilt by the agent every run. That is exactly `scripts.md`'s "checking data with fixed rules" and "commands in a specific order with specific flags". Fragile details are left to the agent: `git symbolic-ref --short refs/remotes/origin/HEAD` prints `origin/main`, so the literal `origin/<default>` doubles the prefix; `merge-tree --write-tree` needs git ≥ 2.38. |
| C8 | 3 | User-invoked in all three harnesses: `disable-model-invocation: true` (`SKILL.md:4`), `opencode/autoinvoke: false` (`:7`), and `agents/openai.yaml:1-2`. |
| C9 | 1 | Hard-coded and stale: `.worktrees/` (`SKILL.md:57, 94`). `agent-workspace` moved task worktrees "from `.worktrees/` to a visible `worktrees/`" (`agent-workspace/DESIGN.md:103`, commit `eb6d2ea`, five hours after this skill's `133193f`), and they now live outside the repository at `worktrees/<task>/<repo>/`. It also assumes the remote is `origin`. `gh` is optional (`:68-70`). |
| C10 | 2 | One commit, and the idea is stated in `SKILL.md:12-19`. No test scenario. The `.worktrees/` drift shows the project coupling. |
| C11 | 3 | Approval gate on an explicit list, with new items coming back to the user (`:30-32`). Protected items, no forcing, and remote deletion needs a separate request (`:33-41`). Tips are recorded before deletion (`:105-106`). `git fetch --prune` before approval only touches remote-tracking refs. |

**Strengths:**
- The asymmetric-risk framing ("a stale branch left in place costs nothing, a branch deleted with unpushed work loses it", `SKILL.md:15-19`) sets the default for every unclear case.
- Squash/rebase-merge detection via `merge-tree` is a real gotcha.
  Without it, an agent either keeps every squash-merged branch or force-deletes on a guess.
- The reply carries restore SHAs, so every removal can be reversed with one command.

**Improvements (ranked):**
1. **Fix Empty versus Merged (`SKILL.md:60-73`).** Test Empty first: the tip is an ancestor of the default branch *and* the branch has no commits of its own since it was created.
   Check that with `git reflog show --format=%gs <branch>`, which then shows only `branch: Created from …`,
   or treat an ancestor branch with no upstream and a worktree younger than a day as Empty.
   Otherwise, say that the two cannot be told apart and show both as "Merged or never started" without proposing removal.
   Criteria:
   C4, C3.
   Evidence: the skill's own risk rule;
   2607.09510 (acting on an unverified premise, 30.7% of decisive errors).
2. **Replace the stale `.worktrees/` (`SKILL.md:57, 94`) with detection.** Report unregistered directories next to the worktree paths that `git worktree list` shows.
   When the workspace's instructions name a cleanup script for task worktrees, use it instead of raw `git worktree remove`.
   Restate this in a sentence rather than depending on `agent-workspace`.
   Criteria:
   C9, C10, C2.
   Evidence:
   `skill-design/references/interfaces.md:122-144` (detection, workspace instructions as the binding);
   Huang 2611.04456 (project-coupled skills drift).
3. **Move steps 1-5 into a read-only `scripts/inventory`.**
   - It fetches, resolves the default branch whatever the remote is called (with a clear error and the fix `git remote set-head <remote> -a` when HEAD is unset),
     and prints one row per item: item, category, evidence, proposed action.
   - It checks the git version needed for `merge-tree`.
   - Removal stays in prose behind the approval.

   Criterion:
   C7, plus C3 for the failure path.
   Evidence:
   `skill-design/references/scripts.md:10-24, 46-51`, SkillsBench top pattern, CodeAct.
   The counterweight (scripts raise vulnerability odds, 2601.10338) is minor for a read-only git script.
   The `agent-workspace` template `bin/cleanup-worktree:27-33` shows the same rules already work as code.
4. **Add a post-removal check to Done (`SKILL.md:118-129`):** rerun the inventory and show that exactly the approved items are gone.
   Criterion:
   C4.
   Evidence: 26% of failed runs claim success (2607.09510).

**Retire / merge / split?** No. Consider whether `agent-workspace`'s `bin/cleanup-worktree` and this skill should share one set of rules.
*Vision trade-off "Independence over no duplication" applies:* restate the rules rather than couple the two.

---

## show-me

**Type:** tool-specific skill (Neovim in tmux) for showing code and changes to the user;
it supports supervising and reviewing the agent
· **Value tier:** B (review and supervision support;
environment-specific with scripts, which leans toward A)
· **Weighted score:** 78% (good;
40/51)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 3 | Almost all environment facts and gotchas: the user's `:DiffBase` and mini.diff (`SKILL.md:119-141`), the half-second async wait (`:138-141`), "Take line numbers from `grep -n`… never from memory or from the diff's hunk headers" (`:175-177`), the stale local default branch (`:163-165`), errors suppressed with `:silent!` and unreturned messages (`:225-230`). The tour order (`:166-174`) is the user's preferred output shape. |
| C2 | 1 | The description is a routing rule for model invocation ("asks how a change… works and seeing it in context would help, or wants to review changes", `SKILL.md:3`). But the skill is user-invoked only in every harness (`:4`, `:6`, `agents/openai.yaml`), so these triggers can never fire, and saying "show me" in plain words does not load it. If it were model-invocable, "wants to review changes" would also collide with `review`. |
| C3 | 2 | Assumptions and their failure path are strong (`SKILL.md:21-23, 215-235`). Decision rights over the viewer are clear ("The viewer belongs to the user", `:49-65`). Done is only implied by the reply shape (numbered stops in chat, findings with `file:line`, `:94-99, 196-202`). |
| C4 | 2 | `cmd`/`lua` exit non-zero on error (`scripts/nvim-pane.sh:52-55`), and it asks Neovim for state instead of assuming (`:62-65`). But nothing checks that the tour actually landed: `setqflist` with a wrong path silently creates an empty buffer. |
| C5 | 3 | Fallbacks in a fixed order, not a menu (DiffBase, then fugitive, then plain, `:116-147`). It skips small answers ("not for answers that fit in a sentence or two", `:3`), caps the windows (`:212-213`), and opens a new tab per topic so the user's layout survives (`:55-57`). |
| C6 | 3 | 235 lines, ordered setup, then ownership rules, then recipes, then failures. Readable in one pass. |
| C7 | 2 | A good script interface, shown in a table (`SKILL.md:38-47`), with a per-pane socket, idempotent `open`, and stderr errors. Gaps: `close` returns 0 even when Neovim refuses because of unsaved changes (`nvim-pane.sh:99-103`, fire-and-forget `--remote-send`), although `SKILL.md:47` promises it refuses. The `<Esc>` recovery has the agent build a raw `nvim --server <socket> --remote-send` call (`SKILL.md:233-234`). Usage output includes the `set -euo pipefail` line (`sed -n '2,9p'`, `:105`), and there is no `--help`. |
| C8 | 2 | The mode is set consistently in all three harnesses (`SKILL.md:4,6`; `agents/openai.yaml`). Whether user-invoked is the *right* mode is undecided: the description argues for model invocation, and no DESIGN.md says why it is user-only (commit `77e255a` added the Codex policy without a reason). |
| C9 | 2 | Tool-specific by design, which the vision allows (`docs/vision.md` "such as `show-me` for Neovim in tmux"). It says it needs tmux (`:21-23`) but not Neovim with `--listen`/`--remote-expr` and Lua. `require("custom.diff_base").hunks_to_qflist()` (`:129`) depends on a dotfiles module that only `exists(":DiffBase")` guards. |
| C10 | 2 | Clearly grounded in real failures (`scripts/remote.lua:3-8` explains the spurious E31 errors from `:silent!`). No DESIGN.md for the invocation-mode decision. It is coupled to the dotfiles, and nothing checks it still works. |
| C11 | 3 | "Never edit, write, or reset buffers" and "Close it only when the user asks" (`:58-61`). One viewer per agent pane, so parallel sessions don't share one (`nvim-pane.sh:18-19`). The temp file is removed on exit (`:94-95`). The side effects are visible and local. |

**Strengths:**
- It splits the explanation between the chat ("why") and the viewer ("where") (`SKILL.md:16-17`).
  That is a strong output shape for supervising agent work without pasting fragments.
- Hard-won gotchas sit next to the steps they affect, and `remote.lua`'s header explains the subtle one.
- The script interface follows `scripts.md` well: one entry point, documented in `SKILL.md`, idempotent, with errors on stderr.

**Improvements (ranked):**
1. **Decide the invocation mode and make the description match (`SKILL.md:3-6`, `agents/openai.yaml`).** This is **the user's decision**;
   record it in a short DESIGN.md.
   - (a) Keep it user-invoked: shorten the description to "User-invoked.
     Open code or a change in a Neovim viewer next to the agent, with a numbered quickfix tour…", in the style of `cleanup-worktrees`, add `argument-hint: "[what to show]"`,
     and drop the conversational triggers.
   - (b) Allow model invocation: the only side effect is a pane, and it is limited to sessions inside tmux.
     Remove the three flags and add "not for reviewing a PR or diff for findings (review)".

   Criteria:
   C2, C8.
   Evidence:
   A5/A7 (`disable-model-invocation` is for side effects and user-started tasks), Spence and Vercel (activation), `skill-design/references/triggers.md`.
2. **Close the script gaps in `scripts/nvim-pane.sh`.**
   - Make `close` wait briefly and exit non-zero with "viewer kept: unsaved changes" when the socket is still alive.
   - Add `send <keys>` for the `<Esc>` recovery and use it in `SKILL.md:233-234`.
   - Fix usage to `sed -n '2,8p'` and accept `-h`/`--help` with exit 0.

   Criteria:
   C7, C4.
   Evidence:
   `skill-design/references/scripts.md:46-51` ("fail with the next step"), S5 (`--help`, meaningful exit codes).
3. **Add a `tour` subcommand that reads `file<TAB>line<TAB>note` lines from stdin,** checks each file is readable and the line exists, fails listing the bad entries,
   then opens a tab, sets the quickfix list, and runs `copen | wincmd p | cfirst`.
   This replaces the three near-identical Lua blocks (`SKILL.md:80-92, 125-132, 179-194`) and makes the "line numbers from `grep -n`" rule checkable.
   Criteria:
   C7, C4, C6.
   Evidence:
   SkillsBench (scripts with calibrated defaults), Huang 2023 (external signal).
4. **Make the example consistent with its own rule:** `vim.cmd("DiffBase main")` (`SKILL.md:128`) diffs against the local default branch,
   which `:163-165` warns is stale.
   Use the merge-base with `origin/<default>` in the example.
   Also wrap the `custom.diff_base` call in `pcall`, and name Neovim and tmux as requirements next to `$TMUX` (`:21`).
   Criteria:
   C5, C9.

**Retire / merge / split?** No.
