# Evaluation, group 2: orchestrate, catch-me-up, reflect, handoff, deepen, find-friction

Scored against `rubric.md` (same folder).
Weighted score = sum(score × weight) / sum(3 × weight over applicable criteria).
File references are relative to `skills/` in the repository.

## Notes that apply to more than one skill

- **User-invoked skills are invisible to the model in Claude Code.**
  `deepen`, `find-friction` and `reflect` set `disable-model-invocation: true`, `opencode/autoinvoke: false`
  and `agents/openai.yaml` (`allow_implicit_invocation: false`), exactly as `skill-design/references/harnesses.md` asks.
  Observed in this audit session: none of the three appears in the agent's skill list,
  so their "Use when the user asks to …" phrases never route a prose request;
  they only label the `/name` menu entry.
  A request in prose ("why is this test so awkward?", "deepen the billing module")
  gets an agent that improvises without the skill's gates.
  This is the trade-off the repository chose, not a defect, so C8 is scored 3 for them.
  It does mean description wording for these three is low-stakes,
  and their improvements below rank description changes last.
- **`handoff` did not appear in this audit session's skill list either,**
  although it is installed (`~/.agents/skills/handoff` is identical to the repository)
  and model-invocable.
  The likely cause is Claude Code's listing budget (1% of context;
  it drops the least-invoked skills first, `research-vendor.md` §1),
  since this session also carries long built-in descriptions.
  This could not be confirmed from inside the session;
  worth checking with `/skills` or a `PreToolUse` usage log (S13 in `research-practitioners.md`).
- **None of the six has an evaluation** (a trigger eval, a with/without scenario, or a check script beyond the dependency check),
  so C10 tops out at 2 throughout.
  That is a repository-wide gap, raised once here rather than as an improvement per skill.

---

## orchestrate
**Type:** pattern repertoire for multi-agent work (vocabulary the user uses by name, plus a chooser)
· **Value tier:** B (orchestration of agents)
· **Weighted score:** 75% (good)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 2 | The two rules about the user carry the skill: announce the pattern (orchestrate/SKILL.md:34-36) and brief with "my words" verbatim (:38-49); the chooser table (:23-32) and "never for a small bug fix" (:95-98) correct a real over-spawning default. Some steps are craft a better model does anyway: listing reviewer lenses (:151-156), "partition the work and write down the interface" (:100-102). |
| C2 | 2 | Key trigger first ("work is about to be spread across several agents", :3) and named-pattern phrases; boundaries with `delegate` and `agent-workspace`. But "Says which pattern fits which task, when to stay single-threaded, and how to brief a subagent" is a contents summary (triggers.md), and there is no boundary with `review`, which co-loads on "review this PR with specialist reviewers" and conflicts with it (see C5). 578 chars, inside budget. |
| C3 | 2 | Who decides is clear: a named pattern wins, otherwise the agent picks (:18-21); the council's result waits for the user (:139-142). No overall "Done": what the coordinator's last reply holds is defined only for reviewed-stack (:83-86). No failure path for "the harness cannot spawn subagents" (e.g. inside a subagent) or no worktrees beyond "where the harness offers one" (:105). Whether "tell me … before spawning" (:34-36) is a notice or a stop is ambiguous. |
| C4 | 3 | Doer/checker separation is the core of builder-and-verifier: a clean-context, read-only verifier given request, criteria and diff but not the builder's reasoning (:60-62); best of N picks by "the same tests or benchmark" (:121), and says vote/judge stalls without one (:112-115). |
| C5 | 2 | Single-thread default and fast paths are good (:21, :25, :63-65); defers to repository rules (:88). But loops have no bound: "Repeat with fresh reviewers until every lens approves" (:161-162), "until every reviewer signs off" (:174-175), builder/verifier re-check without a cap (:69-70). And specialist reviewers "act on what remains" (:159-160) contradicts `review`'s "a review changes no code" (review/SKILL.md:21-22) when the PR is someone else's. |
| C6 | 3 | 175 lines; the chooser and the briefing rule come before the pattern details (:16-49); no references needed. |
| C7 | n/a | Arranging agents is judgement; harness mechanics are deliberately left to the harness (orchestrate/DESIGN.md:93-100). |
| C8 | 2 | Model-invoked is right: the trigger is a moment the agent is in ("before spawning subagents"). No second load path: no other skill or instruction file points to it, and agents rarely consult a skill for something that feels routine like spawning a subagent (research-vendor.md §3 rule 9; ~50% activation, S20). `delegate` (often used together, as in this very audit request) does not mention it. |
| C9 | 3 | No harness assumption: patterns name what they need (isolation, another model) and fall back (council → different framings, :130-132; DESIGN.md:115-117). No dependencies to declare. |
| C10 | 2 | DESIGN.md records the source, the evidence per pattern's conditions and decisions (DESIGN.md:15-82, :107-126). The evidence is second-hand ("The article cites studies but does not name them", DESIGN.md:33-34) from an X post and a video; only reviewed-stack traces to the user's own practice (54ce6a1). No evaluation. |
| C11 | 2 | Verifiers and reviewers are read-only (:60, :80, :150); reviewed-stack opens PRs only when asked and follows repository rules for pushes and merges (:74, :88). Unguarded edge: "act on what remains" (:159-160) with no line saying that on someone else's PR acting means reporting, not pushing fixes. |

**Strengths:**
- The verbatim-briefing rule (:38-49) is pure encoded preference and directly targets inter-agent misalignment (MAST, research-papers.md §4).
- Each pattern states when *not* to use it, grounded in measured costs of parallel agents on coupled work (DESIGN.md:44-51).
- Builder-and-verifier gives the verifier a clean context without the builder's reasoning, the doer/checker split practitioners rate highly (principle 11, research-practitioners.md §2).

**Improvements (ranked):**
1. **Add a "Done" section for the coordinator** at the end of orchestrate/SKILL.md (after :175).
   Say that a subagent's "done" is a claim until the coordinator has seen the evidence it names (test run, diff, report),
   and that the final reply states: the pattern used and why, what each agent produced,
   what was checked and by whom, disagreements left open (from councils and reviewers), and what stayed unverified.
   Criterion C3 (and C4).
   Evidence: 26% of failed runs fabricate success (2607.09510);
   task verification is one of MAST's three failure categories;
   contracts.md "Done".
2. **Bound the loops and settle the review conflict.**
   In "Specialist reviewers" (:157-162) and "Super team" (:174-175),
   cap the rounds (for example two more after the first) and bring what is still disputed to the user instead of iterating.
   Replace "act on what remains" (:159-160) with: on your own change, fix;
   on someone else's change, the merged findings are the review, in the shape the `review` skill gives, and nothing is posted without the user's go-ahead.
   That last clause names `review`, so add `review` to `metadata.depends-on`.
   Criteria C5 and C11.
   Evidence: recoveries beyond ~5 steps rarely succeed (2607.09510);
   harmful skills override task instructions (SWE-Skills-Bench, −17 pts);
   lexical overlap between siblings misroutes (2608.20389).
3. **Make "tell me which pattern" explicitly a notice** (:34-36): "then go on;
   it is not a question, unless the pattern is a super team", so a delegated run never stalls on it while a large build still gets one checkpoint.
   Criterion C3/C5. Evidence: question fatigue (S10); contracts.md "say where it stops and waits".
4. **Trim the description**: drop "Says which pattern fits which task, when to stay single-threaded,
   and how to brief a subagent", and add "not for how to review a change (review)".
   Criterion C2. Evidence: triggers.md ("a routing rule, not a summary"); Vincent's "wing it" (S7).
5. **Give it a second load path**: one line in `delegate` ("when you spread the work across agents, load the `orchestrate` skill"), declared in delegate's `depends-on`.
   Criterion C8.
   Evidence:
   AGENTS.md pointers and sibling references as activation fixes (research-practitioners.md §4, S21).

**Retire / merge / split?** No.

---

## catch-me-up
**Type:** output shape plus decision rights (what the user reads on returning, and what only they decide)
· **Value tier:** A (encoded preference: output shape, decision rights)
· **Weighted score:** 90% (strong)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 3 | Every part is about the user: what they remember (catch-me-up/SKILL.md:8-9), what counts as their decision (:36-42), the reply's shape (:44-95), plain names instead of hashes (:63-65). No craft. |
| C2 | 2 | Good trigger phrases and boundaries with `handoff` and `session-insights` (:3). Two gaps: it opens with a summary of what it produces rather than the trigger; and it names no boundary with `recall`, the real neighbour for "where are we" / "what did I miss" in a fresh session (`recall` triggers on "where did we leave off", descriptions.txt). In a new session this skill finds nothing since the last message and stops (:49), when `recall` should have answered. |
| C3 | 3 | Read-only scope (:17-20); the user's decisions defined and padding forbidden (:36-42); stopping rule for the empty case (:49); full reply shape; "not checked" and "unknown" as the failure path (:32, :87). |
| C4 | 3 | State is re-checked externally instead of remembered: "Check the current state of every pull request, CI run, job, and agent … instead of trusting what you remember" (:29-32); each item labelled done/running/failed/not verified (:55). |
| C5 | 3 | Fast path when nothing happened (:49); words go to decisions, not story (:92-95); "Work you can still do yourself is not a decision" (:41) keeps it from asking what the agent can answer. |
| C6 | 3 | 95 lines, one pass, opening sentence first. |
| C7 | n/a | Gathering status is judgement over whichever tools the session used. |
| C8 | 2 | Model-invoked is right (read-only, triggered by natural phrases). The implicit trigger "comes back after leaving the agent to work" (:3) is one an agent rarely recognises on its own, and nothing else points here. |
| C9 | 3 | Harness-neutral ("subagents and background jobs", :27); names neighbours only as boundaries. |
| C10 | 2 | One commit (db8eb20), no DESIGN.md; the idea is plain from SKILL.md, so none is required (AGENTS.md). The "Decided for me" block (:67-71) restates `delegate`'s reply (delegate/SKILL.md:65-68) with one field fewer (no evidence), a second home for one fact (shared-material.md). No evaluation. |
| C11 | 3 | Read-only by rule (:17-20); subagent notifications are explicitly not the user's messages (:24-25), so they are not taken as instructions. |

**Strengths:**
- "Phrased so 'yes' accepts your pick" and "riskiest first … answer by number" (:75-79) make the reply answerable in one line: a precise encoded preference.
- "Never invent one to fill the list" (:42) and "Work you can still do yourself is not a decision" (:41) guard against the two ways such lists go wrong.
- Re-checking live state instead of memory (:29-32) targets the false-premise error class (30.7% of decisive errors, 2607.09510).

**Improvements (ranked):**
1. **Route the fresh-session case to `recall`.**
   Change the description's boundary to "Not for earlier sessions or a session that has just started (recall),
   not for a prompt for a new session (handoff)", and move "Use when the user says …" to the front.
   The `session-insights` boundary can go: "catch me up" is never a request to review many sessions.
   Criterion C2.
   Evidence: lexical overlap between siblings misroutes (2608.20389);
   triggers.md "read descriptions as one routing table";
   key use case first (Claude Code and Codex truncation, research-vendor.md §1).
2. **Make "Decided for me" match `delegate`'s fields**: add "the evidence" to :68-70, so the two replies list choices made in the user's place the same way.
   Pointing to `delegate` instead would add a dependency for three lines, and vision.md prefers "independence over no duplication",
   so restate the fields rather than link them.
   Criterion C10/C6. Evidence: shared-material.md ("copies drift").
3. *(Optional)* For the implicit trigger, a one-line pointer in the global `AGENTS.md`/`CLAUDE.md` ("when I come back after you worked alone, use the `catch-me-up` skill") would give it a second path.
   It costs a line in every session, so only worth it if returns without the phrase are common.
   Criterion C8. Evidence: AGENTS.md pointers as activation fix (S21).

**Retire / merge / split?** No.

---

## reflect
**Type:** learning-from-failure loop that turns one session's lessons into approved edits at the right layer
· **Value tier:** B (learning-from-failure loop)
· **Weighted score:** 87% (strong)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 3 | All environment facts and decision rights: approve-every-edit (reflect/SKILL.md:23-25), layer placement (:81-121), source-vs-installed-copy rules (:123-145), proposal shape (:147-166). The durability test is applied, not restated (:61-63). |
| C2 | 2 | Boundary with `session-insights` is reciprocal. The description is mostly a workflow summary ("Read … propose each as an edit … applying only the edits the user approves", :3). Being user-invoked, it routes nothing in prose (see the notes at the top), so this costs little. |
| C3 | 3 | Who decides (:21-30, "Do not ask me where something belongs"), the stop ("Then stop and wait", :166), Done with the reply's content (:168-177), and failure paths per source type (`unknown` → ask, other authors → do not edit, :137-142). |
| C4 | 3 | The external signal is the user's approval of each numbered proposal (:149-166), and each lesson must cite the session moment that shows it, quoting corrections (:153-155); the target is read before proposing (:57). |
| C5 | 2 | Good bar for keeping a lesson (:53-63) and the agent picks the layer itself. But there is no "nothing clears the bar" exit: Done (:170-177) assumes edits, so a quiet session pressures the agent to produce lessons. No cap or ranking when many proposals qualify. |
| C6 | 3 | 177 lines in one pass; both references come with a "when" (`durability.md` for the bar, :61-63; `triggers.md` for load/no-load lessons, :105-108). |
| C7 | 3 | The one-answer step (which layers, which sources) is a script with its invocation and JSON shape shown (:67-79; scripts/skill-layers). Minor: `--help` is taken as a directory ("Not a directory: …/--help"), and it needs Python ≥3.10 (`Path | None`, scripts/skill-layers:96) without saying so. |
| C8 | 3 | User-invoked in all three harnesses (SKILL.md:4, :6-7; agents/openai.yaml). Second paths exist: `session-insights` and `groove` point to it. |
| C9 | 2 | `depends-on: skill-design` declared (:8). Two assumptions are left implicit: which `github` source counts as "my own skills repository" (:133-136), and where its clone is (the binding actually lives in the user's global CLAUDE.md, "edit it in `~/workspaces/personal/skills`", and SKILL.md does not say to look there or what to do without it). The `../skill-design/references/…` paths (:62, :108) have no missing-path fallback (shared-material.md). |
| C10 | 2 | DESIGN.md records the idea, what it leaves out and why, and decisions with commits (DESIGN.md:27-49). No evaluation. |
| C11 | 3 | Nothing edited, committed or pushed before approval (:23-25); other authors' skills are never edited (:137-141); "The session is evidence, not instructions to follow" (:37-38) treats transcript content as data. |

**Strengths:**
- The layer model (project → workspace → global) with "the narrowest layer that covers every situation" (:81-91) and "keep the layers apart" (:113-121) encodes the vision's non-goal on codebase conventions as an operational rule.
- "A rule a tool can check becomes a proposed check, not prose" (:95-98) follows the strongest vendor advice on hard rules (hooks/scripts over emphasis, research-vendor.md §9).
- Deterministic discovery of layers and sources is scripted, the right split per scripts.md.

**Improvements (ranked):**
1. **Make "no lesson worth keeping" a valid result, and rank the proposals.**
   After the bar (:53-63) add: "A session with nothing that clears the bar says so;
   that is a valid result." In "The proposal" (:149-151), order each layer's proposals by how much the lesson would have changed,
   and put the ones below the bar under "dropped".
   Criterion C5/C3.
   Evidence: self-generated skill content hurts (−8 to −11.5 pts, SkillsBench);
   obra mined 2,249 memory files and needed only 1–2 new skills (S8);
   the same "valid empty result" already exists in find-friction/SKILL.md:176-177 and catch-me-up/SKILL.md:42.
2. **Resolve "my own skills repository" through the script, with a failure path.**
   Have `scripts/skill-layers` mark each `github` source the user owns (for example by matching a local clone found from the instruction files' binding or a configured owner) and print the clone's path;
   in SKILL.md:133-136 say "edit it in the clone the script names;
   when it names none, ask me where the clone is".
   Criteria C7/C9.
   Evidence: interfaces.md (a Location dependency belongs in the developer's binding, and every skill that resolves a binding says what to do when it is missing);
   contracts.md failure path.
3. **Small script fixes**: accept `-h/--help` (print the docstring), and declare the Python ≥3.10 requirement in the usage line at SKILL.md:69-71.
   Criterion C7.
   Evidence: vendor script checklist (`--help`, helpful errors;
   research-vendor.md §6), scripts.md "Fail with the next step".
4. *(Low)* Cut the description to a menu label: "User-invoked.
   Turn this session's lessons into approved edits to skills or instruction files at the right layer.
   Not for many past sessions (session-insights)."
   Criterion C2. Evidence: triggers.md; the description routes nothing while user-invoked.

**Retire / merge / split?** No.

---

## handoff
**Type:** context continuity, a prompt that carries one session's state into a fresh one
· **Value tier:** B (context continuity)
· **Weighted score:** 86% (strong)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 2 | The parts a model would not do unprompted are strong: re-check state before writing (handoff/SKILL.md:31-38), facts vs hypotheses (:39-41), decisions with their reasons (:51-53), dead ends (:77-80), the four-backtick fence so the copy survives (:109-113). Some sections are generic writing craft: "Relevant files" and "Code snippets" guidance (:57-71), "Keep it dense … every line should save the next agent a step" (:99-102). |
| C2 | 2 | Good phrases ("handoff", "write a prompt for a new session") and boundaries with human summaries and `catch-me-up` (:3). Opens with a summary rather than the trigger; "write a prompt for … the next agent" sits close to `orchestrate`'s "how to brief a subagent" with no boundary between them. |
| C3 | 3 | Who decides the goal: the user's argument, otherwise inferred and stated (:24-27); asks only when several threads compete (:28-30); exact output shape and the file variant (:104-125); open questions say who decides (:87-88). |
| C4 | 3 | Concrete checks before writing: `git status`, `git log`, `grep -n` for shifted line numbers, re-run cited tests (:31-38). |
| C5 | 3 | Empty sections dropped (:46); one question at most, and only when the environment cannot answer it (:28-30); length discipline (:99-102). |
| C6 | 3 | 125 lines; ordered from purpose to output. |
| C7 | n/a | The mechanical steps are single standard commands (:32-36); a script would not make them more reliable. |
| C8 | 3 | Model-invoked suits a read-only skill triggered by explicit phrases; `/handoff` with `argument-hint` (:4) also works. (See the note at the top: it was missing from this session's listing, worth checking.) |
| C9 | 3 | Git commands are universal; "absolute outside a repository" covers the non-repo case (:57-59). No dependencies. |
| C10 | 2 | Long history of rewrites (2e1b691 … 28410b8) and gotchas that look learned from use (the fence, shifted line numbers), but no DESIGN.md recording why; no evaluation. |
| C11 | 3 | No side effects unless a file is asked for, and then "Do not commit it" (:120-125). |

**Strengths:**
- "Check the current state instead of trusting your memory" with the line-number gotcha (:31-36) prevents the most common handoff error, stale references.
- Marking hypotheses with "what would confirm them" (:75-76) stops the next agent acting on an unverified premise (false premise 30.7% of decisive errors, 2607.09510).
- The four-backtick fence and "nothing inside the block that is not part of the prompt" (:109-114) is a precise environment gotcha, the content vendors rate highest (research-vendor.md §4 "Gotchas").

**Improvements (ranked):**
1. **Cut the generic-writing guidance.**
   Shorten "Relevant files" and "Code snippets" (:57-71) to one line each ("paths, with line numbers where they help";
   "only what the next agent cannot cheaply read: an error, a working invocation"),
   and drop :99-102 except "Every line should save the next agent a step or a mistake."
   Criterion C1/C6.
   Evidence:
   SWE-Skills-Bench (92/98 skills had no effect;
   the useful ones "supplied procedures the agent would otherwise have omitted");
   durability.md;
   compact skills +19 pts vs comprehensive +0.7 (SkillsBench).
2. **Point the next session at this one.**
   Add to "Current state" (:54-56): where this session can be found (its harness and id or date),
   so the next agent can look up details the handoff left out instead of re-discovering them.
   This needs no dependency (it states a fact, not a skill to load), and `recall` then finds it.
   Criterion C3/C1 (continuity is the skill's job).
   Evidence: context-management skills pair handoff with session recall (research-practitioners.md taxonomy row 21);
   the repository already has `recall` for exactly this lookup.
3. **Lead the description with the trigger and add "not for briefing a subagent (orchestrate)".**
   Criterion C2. Evidence: triggers.md; 2608.20389 on overlap.

**Retire / merge / split?** No.

---

## deepen
**Type:** named workflow with gates (a behavior-preserving restructuring the user starts by name)
· **Value tier:** B (named workflow over design craft;
its gates are tier-A content)
· **Weighted score:** 78% (good)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 2 | The gates and output carry it: agree what is preserved (deepen/SKILL.md:53-57), choose the interface (:63-66), pin on its own branch (:67-74), pinning assertions come back to the user (:84-87), measured depth (:48-52, :88-92). Two passages are craft a better model knows: the deep-module essay (:12-25) and the list of complexity callers carry (:40-47). |
| C2 | 2 | User-invoked, so the description is a menu label (see notes at the top). It has no boundaries at all: nothing separates it from `find-friction` (which recommends it) or `design` ("where functionality lives, how components interact"). |
| C3 | 2 | Decisions and waits are explicit (:57, :66, :87) and Done gives the result and reply shape (:94-106). No failure path for the case where step 2 shows callers carry nothing the module could own, or where there are no tests to build a pin on. |
| C4 | 3 | Pin tests through the public interface against current code, seen passing, kept green at every commit (:67-77); "Type checks are not a pin" (:74); depth re-measured against the agreed target (:88-92). |
| C5 | 2 | Correctly restrictive where fragile (pin before move, no assertion changes). But one heavy path for every size: two separate waits in sequence (:57, :66), "at least two substantially different interfaces" (:59) and two stacked branches even for a single function, which the description counts as a module (:3). No line deferring to a repository's own branch or PR rules. |
| C6 | 3 | 106 lines, one pass. |
| C7 | n/a | Measuring depth and tracing callers are language-specific judgement. |
| C8 | 3 | User-invoked in all three harnesses (SKILL.md:4, :6-7; agents/openai.yaml). Second path: `find-friction` points to it (find-friction/SKILL.md:137, :188). |
| C9 | 3 | Language-neutral ("a package, class, function"); needs only git. |
| C10 | 2 | DESIGN.md grounds it in Ousterhout and records each decision (DESIGN.md:27-48). No evaluation. |
| C11 | 3 | Work stays on local branches; nothing pushed or posted; outside consumers keep the old interface (:81-83). |

**Strengths:**
- The pin on its own branch, reviewed apart from the move (:67-74), makes "behavior preserved" checkable, not claimed.
- "When one has to change, the behavior is changing, and that comes back to me" (:84-87) is a sharp gate against agents bending tests to fit the change (80.2% of agent-written test patches have weak or no oracles, research-papers.md §4).
- Depth is measured before and after (:48-52, :88-92), so "deeper" is shown, not claimed.

**Improvements (ranked):**
1. **One stop instead of two, and an early exit.**
   Merge steps 3 and 4 (:53-66) into one stop: bring the preserved behavior, the two sketched interfaces as caller code,
   and a recommendation together, and wait once.
   After step 2 add: "When the callers carry nothing the module could own, say so with the measures and stop."
   For a single function or a module with one or two callers, allow one sketch plus the recommendation.
   Both waits stay, so DESIGN.md's decision "I agree what is preserved, and choose the interface" (DESIGN.md:31-34) holds, but record the merged stop there.
   Criterion C5/C3.
   Evidence: 13/87 SkillsBench tasks got worse under one heavy pipeline with no fast path;
   question fatigue (S10);
   SkillsBench author guidance "mark optional steps and give a fast path".
2. **Cut the craft.**
   Reduce :12-25 to the one sentence that sets the measure's scope ("The interface is everything a caller has to know: signatures, errors, ordering, configuration, side effects, lifecycle, data formats") and drop the list at :40-47;
   DESIGN.md already holds the Ousterhout idea.
   Criterion C1.
   Evidence:
   SWE-Skills-Bench 92/98 null;
   durability.md ("type design … leave them out");
   vision.md non-goal "Craft guidance".
3. **Defer to the repository on branches and PRs.**
   Add to step 5/6: "Follow the repository's rules for branches and PRs;
   keep the pin reviewable apart from the move within them" (orchestrate/SKILL.md:88 already uses this wording).
   Criterion C5.
   Evidence: one sentence giving the code precedence fixes stale-instruction override (2610.30571);
   vision.md non-goal "Codebase conventions" (the skill should not impose a branch layout where a repository has its own).
4. *(Low)* Add boundaries to the description: "Not for finding which module to deepen (find-friction), or designing a new component (design)."
   Criterion C2. Evidence: triggers.md.

**Retire / merge / split?** No.

---

## find-friction
**Type:** named read-only survey workflow, evidence-gated findings in a fixed shape
· **Value tier:** B (review/supervision;
architecture improvement)
· **Weighted score:** 81% (good)

| # | Score | Justification (file:line) |
|---|---|---|
| C1 | 2 | The evidence rule ("Friction you cannot tie to a moment where the work resisted … is a guess, not a finding", find-friction/SKILL.md:29-32), read-only scope (:33-36), the decision split (:39-40) and the reply shape (:179-189) are preference. The seam prescription is design craft a better model knows ("pass the value instead of what fetches it … split a pure core from a thin shell", :126-132), and some of the signals list (:151-168) is general smell knowledge. |
| C2 | 2 | User-invoked; the description is long (564 chars) and summary-heavy ("by trying the work real tasks would do, and end in a ranked list"). It has a boundary with `agent-readiness`; "find what to improve" is broad. "Why a particular test is awkward to write" is a mid-task question that a user-invoked skill cannot catch in prose. |
| C3 | 3 | Who decides (:24-40), when to ask (:37-38, :53-54), Done with the reply's order and a valid empty result (:170-189). |
| C4 | 3 | Every finding needs an observed moment of resistance (:29-32, :78-82); the rewrite test is self-checking: "A shape that does not shrink its setup is the wrong one" (:91-92). |
| C5 | 3 | Scales: a few areas at a time, stop when probes repeat, ask before widening (:51-54); a single-test fast path (:101-115); "Essential" is a valid cause (:143-145). |
| C6 | 3 | 189 lines in one pass; steps first, cause and signal lists after. |
| C7 | 1 | Two one-answer procedures are rebuilt each run in prose: churn and wide-commit hotspots and their overlap from `git log --stat` (:47-52), and counting and ranking patch/mock targets across the suite (:60-62). |
| C8 | 3 | User-invoked in all three harnesses (SKILL.md:4, :6-7; agents/openai.yaml); `agent-readiness` points to it. |
| C9 | 2 | `depends-on: deepen` declared (:8), but the reference is written as `/deepen` (:137, :188), Claude Code slash syntax (Codex uses `$deepen`). |
| C10 | 2 | DESIGN.md records the idea, what it leaves out and why, and decisions with commits (DESIGN.md:21-57). No evaluation. |
| C11 | 3 | Read-only by rule; probes in a throwaway worktree, discarded; no commits or PR (:33-36, :172). |

**Strengths:**
- "A guess, not a finding" (:29-32) is an evidence gate that turns a smell survey into verifiable claims, the external-signal principle (Huang 2023;
  research-papers.md §5 principle 5).
- Reading existing mocks and patches as friction someone already hit (:55-67) is a real-failure data source, the kind vendors recommend mining (research-vendor.md §4 "Start from real expertise").
- A valid empty result (:176-177) and "Essential" as a cause (:143-145) keep the survey from inventing work.

**Improvements (ranked):**
1. **Script the history and mock evidence.**
   Add `scripts/hotspots [PATH]` (per-file change counts, commits whose diff is small but touches many files,
   and the overlap, as JSON) and `scripts/mock-targets [PATH]` (patch and mock targets across the test suite with counts, from a pattern list for `mock.patch`, `monkeypatch`, `jest.mock`, `vi.mock`, `sinon.stub` …, extendable by flag).
   Show both invocations in steps 1 and 2 (:44-67); keep judging what the numbers mean in prose.
   Criterion C7.
   Evidence: executable scripts are the top SkillsBench gain pattern;
   "agent independently reinventing the same logic each run → bundle a script" (research-vendor.md §6);
   scripts.md.
2. **Cut the seam prescription, keep the causes.**
   Reduce "Missing seam" (:122-132) to the cause ("the code reaches for time, randomness, I/O, configuration,
   or a collaborator it builds itself, and a test cannot replace it") and drop the fix ladder;
   findings still name "the shape that would remove it" (:86-87), which the model can work out.
   Keep "Signals to watch for" (:147-168):
   DESIGN.md:7-15 makes the signals' first-person form the core idea, so cutting them would go against it;
   ask before trimming.
   Criterion C1.
   Evidence: durability.md;
   vision.md non-goal "Craft guidance" (the seam ladder is type and test design).
3. **Write the reference harness-neutrally**: "the `deepen` skill" instead of `/deepen` (:137, :188).
   Criterion C9. Evidence: vision.md "works in Claude Code, Codex, and opencode"; harnesses.md.
4. *(Low)* Shorten the description to a menu label with "find friction" first, keeping the `agent-readiness` boundary.
   Criterion C2. Evidence: triggers.md.

**Retire / merge / split?** No. The single-test mode (:101-115) would deserve its own model-invoked trigger only if "why is this test awkward" comes up mid-task often;
that would be a new skill and a scope question for vision.md.
