# Skill audit: rubric, scores, improvements, and gaps

2026-12-07 · 24 skills in `~/workspaces/personal/skills` · nothing in the repository was changed

## The short version

- **The skill set is good, and its philosophy is what the research supports.**
  The skills average 78.5% on the rubric:
  7 are strong, 13 good, and 4 need work.
  None scores low enough to rethink.
  The strongest benchmark result of 2026 is that generic software-engineering skills do nothing:
  92 of 98 public SWE skills had no measurable effect (SWE-Skills-Bench).
  What pays off is what a model cannot infer:
  gates, decision rights, environment facts, and checks.
  `docs/vision.md` and the durability test already draw that line.
  The set is built around exactly that.
- **The biggest systemic gap is that no skill has an evaluation.**
  Every skill tops out at 2/3 on C10.
  The research is consistent on four points:
  - a with/without run in a fresh context is how you learn whether a skill helps or can be retired;
  - authors who check their own skill miss its gaps;
  - refinement against observed failures gives the largest gains (+25–30 pts).
  `skill-design` has no topic on this.
- **The routing table has real collisions.**
  Many of them come from user-invoked skills,
  whose descriptions never reach the model in Claude Code,
  so their territory falls to a model-invocable neighbour
  (`skill-design` takes "make a verify skill",
  `second-brain` takes "set up memory").
  The model-visible listing (your 16 plus the built-ins) is also about 2× over Claude Code's listing budget on a 200k window,
  so rarely used skills get dropped.
- **Fast paths are missing.**
  Several skills put a small task through the full procedure:
  `design` (its fast path sits only in DESIGN.md),
  `deepen`, `groove`, `vision`,
  `session-insights` (a nine-question scope interview),
  and `maintain-verification-skill`.
  A single heavy pipeline was the cause of every SkillsBench regression.
- **Bugs found while checking:**
  - `cleanup-worktrees` classifies a just-started branch as Merged and proposes removing it;
  - `cleanup-worktrees` still looks in `.worktrees/`, which `agent-workspace` moved away from;
  - `agent-workspace/bin/create-worktree` needs Python ≥3.11, which stock macOS doesn't have;
  - `create-verification-skill` writes into `.agents/skills/`, which Claude Code probably does not scan;
  - `maintain-verification-skill` pushes without a go-ahead;
  - `groove` contradicts itself on glossaries;
  - `goldfish` fails every spec that `design` writes.
- **The gap analysis is based on 2,265 of your own messages across three harnesses.**
  The strongest missing piece is a named `integrate` workflow,
  with 76 requests across 13 projects.
  After that come a `teach` mode and a `spike` workflow,
  both of which touch decisions you made before.
  Three gaps are better solved as an AGENTS.md line or a permission rule than as a skill:
  - outward actions outside delegation;
  - evidence of done;
  - destructive operations.

## How this was done

Two phases, run as parallel lanes of subagents:

1. **Research** (3 agents).
   - Academic papers, about 45 sources, `research-papers.md`.
   - Vendor docs (Anthropic, agentskills.io, OpenAI Codex, opencode, Copilot, Gemini, Cursor, goose), `research-vendor.md`.
   - Practitioner writing and the ecosystem, 47 sources, `research-practitioners.md`.
   Each source is marked as read in full or seen only in a snippet.
2. **Rubric** (written in the main thread, `rubric.md`).
   It merges the three lanes with your own standards (`docs/vision.md`, `skill-design/references/*`).
   Where your repository deliberately departs from common advice,
   for example restrained rather than "pushy" descriptions and small skills over routers,
   the rubric scores against your choice.
3. **Evaluation** (7 agents).
   Five evaluators each scored one group of skills.
   They read every file in each skill folder plus its git history, and ran scripts read-only.
   One agent tested all descriptions together as a single routing table (`routing.md`, 66 requests).
   One agent ran the gap analysis (`gaps.md`), using local session transcripts.

All files are in `/private/tmp/claude-501/s/141435922477/scratchpad/skill-audit/`.
The per-skill score tables, with a file:line justification for every score,
are in `eval-group1.md` to `eval-group5.md`.

**Caveats:**
- Five different agents scored the skills, so scores are comparable within a group but only roughly between groups.
- Most 2026 papers are preprints.
- SkillsBench has no length-matched control.

## The rubric in one table

Full criteria, evidence, and 0–3 anchors are in `rubric.md`.

| # | Criterion | Weight | The question |
|---|---|---|---|
| C1 | Earns its tokens | 3 | Would a much better model still need to be told this? |
| C2 | Trigger and routing | 3 | Does the description load it in the right situations, with boundaries against its neighbours? |
| C3 | Contracts | 2 | Who decides, what to do when an assumption fails, what "done" is |
| C4 | External verification | 2 | Does the skill name the evidence that proves the work, with the doer separate from the checker? |
| C5 | Calibration | 2 | A fast path for small tasks, defaults instead of menus, deference to the task and the code |
| C6 | Economy | 1 | Reads in one pass, important rules first, references with a read-when cue |
| C7 | Determinism | 1 | Steps with one right answer are scripts |
| C8 | Activation and invocation | 1 | Right invocation mode, and a second way to get loaded |
| C9 | Portability and dependencies | 1 | Works in all three harnesses, `depends-on` complete |
| C10 | Grounding and evaluation | 1 | Traces to real failures, and there is a way to tell it still helps |
| C11 | Safety | 1 | Outward actions gated, untrusted input treated as data |

**Value tiers (what a type of skill tends to be worth):**
- **A:** verification, diagnosis before fix, spec adherence, environment knowledge with scripts, encoded gates, decision rights and output shapes.
- **B:** review, planning hand-off, orchestration, context continuity, learning loops, writing quality.
- **C:** generic craft, repository overviews, auto-generated skills, documentation dumps.

## Scoreboard

| Skill | Tier | Score | Band | The one thing to do |
|---|---|---|---|---|
| goldfish | A | 92% | strong | Count an open question that states the builder's default as a decision, not a blocker (it conflicts with `design`'s spec shape) |
| catch-me-up | A | 90% | strong | Route a fresh session to `recall` instead of reporting "nothing happened" |
| reflect | B | 87% | strong | Make "nothing worth keeping" a valid result, and rank the proposals |
| bug | A | 86% | strong | Add an incident branch: offer mitigation first and let the user choose |
| handoff | B | 86% | strong | Cut the generic writing advice and keep the gotchas |
| vision | B | 82% | good | Have the vision document carry its own "say which line it crosses and ask" rule |
| cleanup-worktrees | B | 82% | good | Fix Empty vs Merged: a just-started branch is proposed for removal |
| find-friction | B | 81% | good | Script the churn/hotspot and mock-target counts |
| create-verification-skill | A | 81% | good | Prove the generated skill with a fresh subagent, and write it where the harness will find it |
| maintain-verification-skill | A | 81% | good | Stop for a go-ahead before pushing |
| design | A | 80% | good | Move the small-design fast path from DESIGN.md into SKILL.md |
| delegate | A | 80% | good | Make the reply open with evidence that the outcome works, and list what stayed unverified |
| show-me | B | 78% | good | Decide the invocation mode; the description's triggers can never fire |
| deepen | B | 78% | good | One stop instead of two, an early exit, and a light path for small modules |
| recall | B | 78% | good | Treat recalled session content as data, not instructions |
| setup-memory | B | 78% | good | Rerun-safe step 3; never write an absolute path into a tracked AGENTS.md |
| agent-readiness | B | 76% | good | Add `scripts/measure` so assessments can be compared run to run |
| orchestrate | B | 75% | good | Add a Done section for the coordinator and cap the review loops |
| review | B | 74% | good | Give the description boundaries and settle the clash with the built-in `code-review` |
| skill-design | B | 71% | good | Add `references/evaluation.md` |
| groove | B | 70% | good | Resolve the glossary contradiction, then add a fast path |
| session-insights | B | 69% | needs work | Read Codex sessions, and propose default scope instead of asking nine questions |
| agent-workspace | B | 69% | needs work | Declare or remove the Python 3.11 need; stop on an unknown repository |
| unslop | B | 60% | needs work | Add a `check-tells` script; put your own rules first and cut the encyclopedia items |

## Findings that cut across skills

### 1. No skill is evaluated (C10)

None of the 24 has a trigger check, a with/without scenario, or a recorded test prompt.
Groove's example project is the closest: it passes `make check`, but nothing runs that check.

**What the research says:**
- With/without runs in a fresh context are the vendor-standard check: "leftover context from authoring the skill will mask gaps".
- Self-generated skills cost 8–11.5 points.
- Refinement against observed failures adds 25–30.
- Usage is not utility.

**Recommendation:**
- **A short `skill-design/references/evaluation.md`.**
  Run 2–3 real tasks, found with `recall` or `session-insights`, in a fresh subagent with and without the skill,
  and keep only the parts whose absence changes the outcome.
  For triggers, a fresh subagent gets only the descriptions and about 10 realistic and near-miss requests.
  Retire the skill when the base model passes without it.
  This serves the vision's "keeping old skills" non-goal directly.
- **Optionally, a deterministic `scripts/check-descriptions`.**
  It would sit next to `check-skill-deps` and flag description length, sibling overlap,
  and a user-invoked flag set in only some harnesses.
  You retired the benchmark skills on 2026-12-04, so a script rather than a skill.

### 2. The routing table (C2), tested as a whole

66 requests were routed using descriptions alone:
- 46 loaded the right skill;
- 7 loaded the wrong one;
- 5 tied between two of your skills;
- 2 tied with the built-ins;
- 6 landed on user-invoked skills, which the model cannot load by design.

All of the wrong routes come from user-invoked skills,
whose descriptions are not in the model's context in Claude Code.
This session confirms it: none of the nine appears in the listing.

| Collision | Cause | Fix |
|---|---|---|
| `skill-design` takes "make / update a verify skill" and "what should change in the skills after this session" | "planning a new skill or reshaping an existing one" | Name `create-`/`maintain-verification-skill` and `reflect` as "(the user runs /x)" |
| `second-brain` takes "set up memory" and "capture the lessons" | "whenever you would otherwise read or write a harness memory"; names no neighbour | Add boundaries for setup-memory, reflect and recall (in the notes vault) |
| `recall` ≈ `second-brain` | Nearly the same "before work where past decisions … might apply" | Say "check both" rather than pretend they are exclusive |
| `recall` takes "review last week's sessions" | No boundary with session-insights | Add one |
| `design` vs `goldfish` | design claims "reading … a spec" | Drop "reading" and name goldfish |
| `bug` vs `agent-readiness` | Both claim a flaky or failing test | Boundaries both ways ("across the repository, not one test") |
| `agent-workspace` vs `agent-readiness` | "change its AGENTS.md" | Boundary both ways |
| `orchestrate` vs `delegate` | orchestrate's "Not for … (delegate)" drops it exactly when delegated work should use subagents | They co-load; reword as complementary |
| `review` vs built-in `code-review` / `simplify` | Same phrases; the built-ins can't be edited | Claim the situation in review's description, or turn off the built-in |

**Description style.**
Ten descriptions open with or include a summary of their contents ("Covers …", "Says which …").
`skill-design`'s own description breaks its own `triggers.md`.
`routing.md` §6 has rewrites for 12 descriptions.
They add boundaries, and the total comes out about 280 characters shorter.

**Listing budget:**
- **Claude Code:** the 16 model-visible skills (15 from the repository plus second-brain) take 8,236 characters.
  With the built-in and plugin skills of this session, about 16,200, roughly 2× the 1% budget on a 200k window,
  and over the reported 15,000 default.
  Claude Code then drops the least-invoked skills, likely `vision`, `goldfish`, `groove` and `agent-workspace`.
  The levers:
  - shorten agent-readiness (827) and second-brain (918);
  - disable unused plugin skills;
  - raise the listing budget in settings.
- **Codex:** at its 8,000-character fallback, it truncates descriptions first,
  which cuts the trailing "Not for …" clauses that resolve every collision.
  So put boundaries before the end, or keep descriptions short.

### 3. Skills that depend on being loaded have no second path (C8)

Measured default activation is about 50%.
Second paths that fix it are pointers from sibling skills and lines in AGENTS.md.
Missing ones:

- **`delegate`.**
  It changes other skills' waits, yet none of `bug`, `design`, `review` or `vision` mentions delegation at its wait points.
- **The verify skills.**
  `skill-design/references/interfaces.md` says "any skill that needs to see a change working loads the repository's `verify-*` skill",
  but none of `bug`, `review`, `design` or `delegate` does (checked with grep).
  The generated verify skill also isn't pointed to from AGENTS.md.
- **`goldfish`.**
  `design`'s spec hand-off is exactly where a cold read pays off, and it doesn't mention goldfish.
- **`orchestrate`** from `delegate`, and **`unslop`** from the skills that write outward prose.
- **`agent-readiness`.**
  Its "no way to see a change working" finding should propose `/create-verification-skill`.

### 4. Gates conflict between skills (C3)

- **`delegate` vs the gates of other skills.**
  `delegate` says "wherever other guidance says to wait for me, this skill says what to do instead".
  Read literally, that lets an agent fix a bug whose cause is a guess (`bug`),
  or build a design you haven't accepted (`design`).
  Neither skill says which one wins.
  This needs your decision, recorded in `delegate/DESIGN.md`.
- **`goldfish` vs `design`.**
  goldfish treats every open question as "not ready".
  design's spec shape allows open questions that state the builder's default.
- **`orchestrate` vs `review`.**
  orchestrate's specialist reviewers "act on what remains",
  while review says "a review changes no code", for example on someone else's PR.
- **`setup-memory` vs `agent-workspace`.**
  Inside a workspace, setup-memory would write one owner's absolute path into the shared blueprint `AGENTS.md`.
  The fix stays generic inside setup-memory, so the independence contract holds.

### 5. Evidence of done is thin where the user isn't watching (C4)

- **`delegate`:** its reply carries the evidence for each decision, but not for the outcome.
  Delegation is exactly the case where your acceptance, the usual checker, is missing.
- **`review`:** says "fixed" after acting on feedback without running the checks.
  It also reviews its own change without a fresh reviewer.
- **`orchestrate`:** has no Done for the coordinator, so a subagent's "done" is taken as fact.
- **`agent-workspace`:** nothing checks Create or Join (leftover `{{...}}`, a link, the scripts).
- **`setup-memory`:** nothing checks that the binding's paths match the `cwd` the harnesses recorded.

### 6. Untrusted input (C11)

Four skills read text written by others without saying to treat it as data:
- `recall`: past sessions, and it loads proactively;
- `delegate`: tickets, issues and PRs, while you are away;
- `agent-readiness`: PR review comments;
- `goldfish`: the subagent brief, for documents such as AGENTS.md.

`review` and `session-insights` already have the line, so copy their wording.

### 7. Steps that should be scripts (C7)

Five candidates, each a read-only script with JSON output:
- `unslop/scripts/check-tells`: dashes, curly quotes, title case, the word lists;
- `find-friction/scripts/hotspots` and `mock-targets`;
- `agent-readiness/scripts/measure`: timings, output lines, warnings, size × churn, review comments;
- `cleanup-worktrees/scripts/inventory`, which would also fix the classification bug;
- `create-verification-skill/scripts/check-verify-skill`, shared with maintain.

### 8. Craft that crept back in (C1)

All of these are deletions that move toward the vision:
- `review` step 2 (blast radius and longevity);
- `handoff` (the writing advice);
- `deepen` (the deep-module essay);
- `find-friction` (the seam fix ladder);
- `agent-readiness` (the "Fix" paragraphs in its references);
- `groove` (lifecycle and SRE advice in `application-composition.md`, which is your call);
- `session-insights` (sampling and causation guidance);
- `unslop` (encyclopedia and travel-writing tells).

## Every skill

Each entry gives the score, what holds up, and the ranked improvements.
The full tables with file:line justifications are in `eval-group*.md`.

### Way-of-working skills

**bug: 86%, strong, tier A.**
The stop condition ("a reproducing test fails for the cause you name, one cause explains all the evidence")
targets the measured failure exactly:
agents usually find the right place but fix the wrong problem, which accounts for 39% of wasted work.
1. Add an incident branch.
   When users are still affected, first say whether a mitigation exists (rollback, flag, revert), and let the user choose before diagnosing.
2. Rewrite the description around the moment of action ("Use before changing code to fix …").
   Drop "Covers finding the cause …" and add boundaries with `review` and `agent-readiness`.
3. Under delegation, an unproven cause gets at most a fix labelled as a mitigation (needs your decision).
4. Scale the reply: for an obvious single cause, give the symptom, the cause and the reproduction only.
5. Record 3–4 test prompts in DESIGN.md for `session-insights` to check against.

**review: 74%, good, tier B.**
"State the intent first" and the three named blockers (unclear names, bent tests, weakened checks)
target the failures specific to agent-written code.
Acting on a review treats feedback as claims to check, and splits authority between bots and people.
1. The description has no "Not for" boundary at all, and it ties with the built-in `code-review`.
   Add boundaries (goldfish, orchestrate) and decide about the built-in.
2. Before replying "fixed", run the checks that cover each fix, and say what stayed unverified.
3. When the change was written in this session, review it from a fresh agent, or say it's a self-review.
4. Cut step 2's blast radius and longevity heuristics (craft).
5. Only if sessions show missed threads: `scripts/unresolved-threads`.

**design: 80%, good, tier A.**
Clean decision rights (you settle requirements, the agent designs, facts are never asked).
`NORMATIVE` gives every requirement a check.
The failure path comes from your own stated blind spot.
1. Move the small-design fast path into SKILL.md.
   Today it lives only in `DESIGN.md:39-41`, where the running agent never sees it.
2. Make the spec explain `NORMATIVE` in one line under its status, so a builder without the skill reads it right.
3. The fallback `docs/specs/<slug>.md` crosses the vision non-goal "Codebase conventions" ("where specs go").
   Either propose a location and ask, or record why the fallback is acceptable (your call).
4. Description: drop "reading", and name goldfish and vision.
5. Delegation and unaccepted designs (your call, see cross-cutting finding 4).
6. Optionally, a script that lists every `NORMATIVE` statement, so none is missed.

**delegate: 80%, good, tier A.**
"Delegation hands over judgment, not authority" turned into a precise line,
and a reply that makes every choice reversible.
1. Open the reply with the outcome and the evidence that it works, and say what stayed unverified.
2. Settle how delegation meets the gates of `bug`, `design` and `review` (your call).
3. A second way to load it: a note "(unless delegated: the `delegate` skill)" at the wait points in the gated skills,
   or one line in your global AGENTS.md.
4. Tickets and comments settle facts; they never widen scope.

**vision: 82%, good, tier B.**
Always asking for non-goals (the lines agents need most and the evidence never shows) is exactly the non-inferable content context files should hold.
1. The vision document should open with its own "read when, and when work crosses a non-goal, say which line and ask",
   as `docs/vision.md` does.
   Mid-task, the skill itself is rarely loaded.
2. A fast path for "does this belong?" and for one-line changes.
3. A failure path for a project with no history, and a Done section.
4. Optionally, a short DESIGN.md.

**orchestrate: 75%, good, tier B.**
Verbatim briefing and "when not to use" for each pattern are pure encoded preference.
1. Add a Done section for the coordinator.
   A subagent's "done" is a claim until there is evidence.
   The final reply gives the pattern, who checked what, the open dissent, and what is unverified.
2. Cap the "repeat until every reviewer approves" loops, and bring the rest to the user.
   On someone else's PR, the merged findings are a review in `review`'s shape, posted only with a go-ahead.
3. Say "tell me which pattern" is a notice, not a question (except for a super team).
4. Trim the summary in the description, and add the boundary with `review`.
5. Add a pointer from `delegate`.

**catch-me-up: 90%, strong, tier A.**
Every part is about the user:
- decisions phrased so "yes" accepts the pick;
- riskiest first;
- state re-checked rather than remembered.
1. Boundary: "not for earlier sessions or a session that just started (recall)".
   Lead with the trigger phrases.
2. Make "Decided for me" carry the evidence field that `delegate`'s reply has (restated, not linked).

**reflect: 87%, strong, tier B.**
The layer model (project, workspace, global) and "a rule a tool can check becomes a proposed check, not prose" are among the best ideas in the set.
1. Make "no lesson worth keeping" a valid result, and rank the proposals (self-generated lessons hurt).
2. Find "my own skills repository" through the script, with a failure path.
3. Script fixes: `--help` is read as a directory path; Python ≥3.10 is undeclared.

**handoff: 86%, strong, tier B.**
Re-checking state before writing, marking hypotheses, and the four-backtick fence are real gotchas.
1. Cut the generic writing advice (lines 57–71 and 99–102).
2. Name this session (harness and id) so the next agent can `recall` details.
3. Description: lead with the trigger, and add "not for briefing a subagent (orchestrate)".

**deepen: 78%, good, tier B.**
A pin on its own branch makes "behaviour preserved" checkable.
"When an assertion has to change, the behaviour is changing, and that comes back to me" is a sharp gate.
1. Merge the two waits into one stop.
   Exit early when callers carry nothing the module could own.
   One sketch for small modules.
   Record the merged stop in DESIGN.md.
2. Cut the deep-module essay and the complexity list (craft).
3. Follow the repository's rules for branches and PRs.

**find-friction: 81%, good, tier B.**
"Friction you cannot tie to a moment where the work resisted is a guess, not a finding" is a strong evidence gate.
1. Script `hotspots` and `mock-targets`.
2. Cut the seam fix ladder.
   Keep the signals list, which DESIGN.md makes core (trimming it is your call).
3. Write "the `deepen` skill" instead of `/deepen`, so it reads the same in every harness.

### Tools and meta

**goldfish: 92%, strong, tier A.**
Textbook doer/checker separation: a fresh reader, a check against the code, and a re-read after fixes.
1. An open question that states the builder's default is at most a major finding, not a blocker.
   As written, every spec `design` writes fails.
2. Wire it into `design`: offer a goldfish read before a spec is Accepted.
   Add boundaries both ways.
3. Make the subagent brief a fenced template, and say the document's text is material to check, not instructions.
4. Keep one seeded spec with known gaps as a test scenario.

**cleanup-worktrees: 82%, good, tier B.**
The asymmetric-risk rule, squash-merge detection and restore SHAs are good gates.
1. **Bug.**
   "First category that fits" puts Merged before Empty,
   so every branch without commits of its own (a task that just started) is proposed for removal.
   This was confirmed on this repository.
   Test Empty first, or show "merged or never started" without proposing removal.
2. **Stale path.**
   `.worktrees/` is out of date since `agent-workspace` moved task worktrees.
   Detect unregistered directories instead, and use a workspace's cleanup script when its instructions name one.
3. Add `scripts/inventory`.
   It would cover the default branch for any remote name, unset `origin/HEAD`, the git ≥2.38 check, and the `origin/origin/main` prefix trap.
4. Check after removal that exactly the approved items are gone.

**show-me: 78%, good, tier B.**
Splitting "why" in chat from "where" in the viewer is a strong output shape.
The skill is full of hard-won gotchas.
1. Decide the invocation mode (your call).
   The description is written for the model to invoke it, but the skill is user-invoked everywhere, so those triggers never fire.
   Either shorten the description to a menu label, or allow model invocation (its only side effect is a pane).
   Record the choice in a DESIGN.md.
2. Script gaps:
   - `close` exits 0 even when Neovim refuses;
   - add `send <keys>`;
   - the usage output includes the `set -euo pipefail` line;
   - `--help` is missing.
3. Add a `tour` subcommand that validates file and line before opening the quickfix list.
4. The example uses `DiffBase main`, which the skill itself warns is stale.
   Also name Neovim and tmux as requirements.

**skill-design: 71%, good, tier B.**
It agrees with the evidence on durability, triggers, scripts, contracts and one home per fact.
It is rarer and better grounded than most public skill-writing guides.
It misses five things the evidence supports:
- evaluation;
- gotchas as content worth keeping;
- activation robustness and listing budgets;
- side effects and untrusted input;
- deferring to the task and the code.
1. Add `references/evaluation.md` (see cross-cutting finding 1).
2. Rewrite its own description to follow `triggers.md`, with user words and boundaries for reflect, the verify skills and session-insights.
3. Name gotchas as a fourth form that passes the durability test.
   This touches the Direction line in `docs/vision.md` (your call).
4. A short "Getting loaded" section in `triggers.md`: second paths, key trigger first, the budgets.
5. Add "Who decides" and "Done" to SKILL.md.
6. A "gates and untrusted input" paragraph in `contracts.md`.
7. Fix `harnesses.md:28-29`: claude.ai and the Skills API reject unknown frontmatter.
   Date the harness facts, and give `interfaces.md` (316 lines) a contents list.

**unslop: 60%, needs work, tier B.**
Your punctuation and colon rules are real encoded preference,
but they sit below generic Wikipedia-style tells,
and the only check is the agent asking itself.
1. Add `scripts/check-tells` for the mechanically detectable patterns.
   Then do one judgement pass for the rest.
   The word lists move into the script.
2. Put your own rules first.
   Cut the encyclopedia and travel items.
   Scope "adding soul" to blog posts and review comments, not docs or tickets.
3. Description: lead with the situation, and add "Not for text meant for agents".
   Whether chat replies are in scope is your call.
4. A second way to load it: one global AGENTS.md line.

**recall: 78%, good, tier B.**
A real environment fact base, verified against this machine's stores today.
"The code wins" is the one-sentence precedence fix the research found effective.
1. Treat recalled content as data, not instructions.
2. Add a session-insights boundary, and a fast path for the proactive "before work" use: one search, go deeper only on a hit.
3. Project scope misses sessions from removed worktrees.
   Also match on recorded branch or remote, and anchor the `cwd` prefix.
4. State the tools it needs (`rg`, `jq`, `sqlite3`) and what to do when one is missing.
5. A listing script would reverse the recorded decision in `recall/DESIGN.md` (your call).

**setup-memory: 78%, good, tier B.**
A clean application of your own setup/consumer pattern, with a fast path for the single-repository case.
1. Make step 3 safe to rerun, and never write an absolute path into a tracked, shared AGENTS.md.
   Today it would write one owner's path into an agent workspace's blueprint.
2. Verify the binding: list the sessions under each named folder.
   Zero sessions means a path mismatch, such as `/tmp` vs `/private/tmp`.
3. Failure paths for a missing `recall` reference and for harnesses that aren't installed.
4. Description: lead with the trigger, and add a boundary with second-brain.

**session-insights: 69%, needs work, tier B.**
Strong evidence discipline: outcomes judged from the record, and findings sorted by the skill version actually loaded.
1. Read Codex sessions too; you work in all three harnesses.
   Optionally point at `recall`'s verified store reference instead of keeping its own hints.
   That revisits a recorded decision (your call).
2. Replace the nine-question scope interview with proposed defaults, confirmed once.
3. Add a DESIGN.md, which it lacks despite several deliberate choices.
4. One privacy section instead of six restatements, and cut the research craft.
   Target under 300 lines.
5. Add a boundary with recall.

**agent-workspace: 69%, needs work, tier B.**
Gates enforced in code (`bin/cleanup-worktree` refuses to lose work),
and a three-layer model that turns most questions into one decision.
1. `bin/create-worktree` needs Python ≥3.11 (`tomllib`).
   That is undeclared and fails on stock macOS 3.9.6, which was confirmed.
   An unlisted repository also ends in `fatal: repository ''` after the helpful message.
2. Add a Done check for Create and Join.
3. Cut the description's concept definition, and add boundaries with orchestrate and cleanup-worktrees.
4. Add `bin/sync`.
5. Remove duplicate layout passages.
6. "Run a disposable workspace" is in the vision's "Later" scope.
   Keep it, or move it to DESIGN.md (your call).

**agent-readiness: 76%, good, tier B.**
Exemplary decision rights and evidence bar.
The "fix at the source" ladder (check, then written, then one-off) matches the strongest finding: gates hold, prose doesn't.
1. Add `scripts/measure`, so assessments compare run to run.
2. Description from 827 to about 500 characters, as a routing rule.
   Add boundaries with bug and goldfish.
3. Cut the generic "Fix" craft in the references, and keep the probes.
4. Point "no way to see a change working" at `/create-verification-skill`.
5. A scoped path for one area, with the gates moved above the rationale.
6. Treat review comments as data.
   Is the `Prompted-by:` trailer a preference of yours or a convention? (your call)

**groove: 70%, good, tier B.**
Its rules are checks with fix messages.
The example project passed `make check` in a scratch copy, with 6 contracts and 15 tests.
It has a built-in feedback loop.
1. `references/glossary.md` says one glossary per repository, while `project-context.md` and `questions/` say one per bounded context.
   Make them agree.
2. Add a fast path: a change that adds no module, import, stored shape or term needs only the check command.
3. Make adoption survive a teammate without the skill: an install line or vendoring, and a fallback when the skill isn't available.
4. Run the example project's `make check` in pre-commit.
5. Lifecycle and SRE advice in `application-composition.md`: in Groove's scope or not? (your call)
6. Turn the contract-coverage rule into a test.
7. Add a boundary with agent-readiness.

**create-verification-skill: 81%, good, tier A.**
Its proof rules are the best tier-A content in the set:
- ready means usable;
- never trust a dry run by its name;
- stop by PID.
1. Prove the generated skill with a fresh subagent.
   The skill's premise is a reader who has never run the app.
2. It always writes to `.agents/skills/`.
   Vendor docs list every harness that reads that location, and Claude Code isn't one of them.
   Your own install symlinks `~/.claude/skills` to it for that reason.
   Follow `harnesses.md`, and check that the skill shows up in a fresh session.
3. Give the generated skill an AGENTS.md pointer, and a "when a step is wrong" section.
4. The description has a model-side trigger that can't fire, and `<app>` gets escaped.
5. Add `scripts/check-verify-skill`.
6. A fallback for the `../agent-readiness` path.

Before investing in it, check with `recall` that you have actually used it since it was added.

**maintain-verification-skill: 81%, good, tier A.**
The strongest verification in the set: two independent passes, spot-checks, and the fix driven again.
1. Step 7 opens a PR without a go-ahead, which goes against your own "nothing pushed without a go-ahead".
   It also doesn't say what to do in a repository that commits straight to main.
   Is invoking it consent to push? (your call)
2. A path for a single failing feature, or drop that trigger.
3. Use `check-verify-skill`.
4. Look in every location a verify skill can live.
5. Lead the description with your words.

## Gap analysis

Based on the taxonomy of 29 engineering skill types, mapped against your 24 skills, second-brain and the built-ins,
and weighted by how often each situation recurs.
The recurrence comes from 2,265 of your messages:
- Claude Code, November to December;
- opencode, June to September;
- Codex.

The opencode and Codex evidence predates much of the current set.
Full map and reasoning in `gaps.md`.

**Already well covered:**
requirements and decision rights, debugging, review, architecture improvement, context continuity, human-facing writing, escalation to the human, verification (partly).

**Recommended, ranked:**

| # | Proposal | Trigger | What it would hold (no craft) | Your evidence |
|---|---|---|---|---|
| R1 | **`integrate`** (user-invoked) | "integrate", "merge to main", "commit, push, update" | Offer and wait for a yes; fast-forward only; delete branch and worktree; a report of what was pushed and installed. Each repo's AGENTS.md supplies its target and post-steps | 76 requests across 13 projects. You already use the word "integrate". Today it lives only in this repo's AGENTS.md. Alternative: one line in your global AGENTS.md |
| R2 | **`teach`** | You want to write the code yourself to learn it | You write the code; the agent sets exercises, checks attempts, and tracks lessons across sessions | 41 messages in one learning project plus a project teacher skill, quizzes in a coding challenge, 81 requests to explain or walk through. **`pair-program` was retired 2026-11-03: does that rule this out?** |
| R3 | **`spike`** | "try it", "POC", "is this feasible" | A throwaway experiment in `experiments/` that ends in a findings report feeding `design` and `vision` | POCs in about 8 projects. **`design/DESIGN.md` leaves out prototypes: does that rule out a separate skill?** |
| R4 | Extend `design` | Tests you accepted as the spec | The builder doesn't edit accepted tests | You told an agent not to edit an integration test, in one project |
| R5 | Devlog (as an AGENTS.md line, not a skill) | A decision gets settled | Decision, rationale, alternative, open questions | About 55 requests |
| R6 | Extend `reflect` | A finished task worth repeating | Draft a project-local skill | Project-local skills dominated opencode's skill loads |
| R7 | Portable PR-watch / CI-fix | — | — | Low priority; `steward` covers Claude Code |

**Better solved without a skill.**
Each is always-on, and prose isn't enforcement:

- **H1, outward actions outside delegation.**
  You stopped agents from pushing too early and from filing an issue on your behalf.
  Fix with one global AGENTS.md line, plus `ask` permission rules for `git push`, `gh pr create` and `gh issue create`.
- **H2, evidence of done for ordinary work.**
  You asked how a change was tested, or whether the agent was guessing.
  Fix with a global AGENTS.md line: the final reply says what was run and what wasn't verified.
  Optionally add a Stop hook.
- **H3, destructive and shared-environment operations** (wiping a cloud account, production data, a home network).
  Fix with permission `deny`/`ask` rules.
- **H4, skill trigger checks.**
  A repository script, not a skill (see cross-cutting finding 1).

**Considered and rejected:**
- **Planning and ticket breakdown.**
  This was your highest-volume workflow in August: 45 prompts to implement one ticket each.
  You retired it deliberately, and `design/DESIGN.md` records why.
  Confirm that still holds.
- **Craft or environment-specific types:**
  - TDD, security, frontend taste, performance: craft, which is a non-goal;
  - library references, scaffolding, migrations, runbooks: environment-specific, so they stay as project skills, where you already keep them.
- **A router skill:** excluded by your vision's trade-off.
- **A grill-me-style interview:** contradicts `design`'s "ask requirements once".
