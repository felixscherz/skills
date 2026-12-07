# C2 Trigger and routing: the whole set as one routing table

Scope: the 24 repository skills, plus `second-brain` (notes vault) and the Claude Code built-in/plugin skills
that share the same listing in this environment (`code-review`, `simplify`, `run`, `security-review`, `init`, ...).
Method:
I wrote 58 requests (1-58) knowing only the skill names, then read the descriptions and routed.
Requests 59-66 were added afterwards to test collisions I suspected, and are marked as such.
Caveat: the descriptions of the 15 model-invocable skills were already in my own context before I wrote the requests.
Only the 9 user-invoked ones were unseen.

## 1. How the table is actually built

Nine skills are user-invoked only:
cleanup-worktrees, create-verification-skill, deepen, find-friction, maintain-verification-skill, reflect, session-insights, setup-memory, show-me.
All 9 set it consistently in each harness: `disable-model-invocation: true` (Claude Code, opencode),
`metadata.opencode/autoinvoke: false`, and `agents/openai.yaml` `allow_implicit_invocation: false` (Codex).
In Claude Code their descriptions are **not in the model's context at all**.
They only show up in the `/` menu.
So the model's routing table is 15 repository skills, plus second-brain, plus the built-ins.
For a user-invoked skill, the "Use when the user asks to..." clauses route nothing.
The user reads them in the menu, and the model never sees them.
This has two consequences:

- A request in a user-invoked skill's territory loads **nothing**, or **the nearest model-invocable neighbour**.
  That is fine for side-effecting skills (cleanup-worktrees, maintain-verification-skill, reflect, setup-memory).
  It turns into a wrong route when the neighbour has its own plausible procedure (see 17, 18, 31-34).
- Boundaries that point at a user-invoked skill ("not for ...
  (find-friction)") send the model somewhere it cannot go.
  Phrase them as "(the user runs /find-friction)", so the model hands that line to the user.

## 2. Request table

Outcome codes:
OK = correct;
WRONG = another skill loads;
TIE = two skills compete and one is not wanted;
MISS = none loads when one should;
UI = user-invoked by design, nothing loads, no harm;
BUILTIN-TIE = competes with a Claude Code built-in.

| # | Request | Expected | Routed (from descriptions only) | Outcome |
|---|---|---|---|---|
| 1 | "Checkout endpoint returns 500 since this morning, here's the stack trace" | bug | bug | OK |
| 2 | "test_parse_dates fails on CI but passes locally, why?" | bug | bug | OK |
| 3 | "Why does this function return a list instead of a generator?" (works as intended) | none | none (bug excludes it) | OK |
| 4 | "Review PR #482" | review | review + built-in code-review | BUILTIN-TIE |
| 5 | "Address the CodeRabbit comments on my PR" | review | review ("bot findings") | OK |
| 6 | "How should we model multi-tenant billing before we build it?" | design | design | OK |
| 7 | "Write a spec for the export feature we agreed on" | design | design | OK |
| 8 | "Is this spec ready for an agent to build from?" | goldfish | goldfish + design ("reading ... a spec") | TIE |
| 9 | "Check whether our README still matches the code" | goldfish | goldfish | OK |
| 10 | "How ready is this repo for coding agents?" | agent-readiness | agent-readiness | OK |
| 11 | "Our tests are flaky and agents keep tripping on them, fix the setup" | agent-readiness | agent-readiness | OK |
| 12 | "Write the vision and non-goals for this project" | vision | vision (agent-readiness lists "vision ... not written down" but excludes it) | OK |
| 13 | "Does adding a GUI belong in this tool's scope?" | vision | vision | OK |
| 14 | "Where is this module's design making changes painful?" | find-friction | none visible; design weakly ("change that does not fit the current model") | UI |
| 15 | "This module is shallow, make it deeper" | deepen | none | UI |
| 16 | "Refactor payments so its interface hides more" | deepen | none; design weakly | UI |
| 17 | "Make a verify skill for this repo so agents can check their changes" | create-verification-skill | **skill-design** ("planning a new skill") + agent-readiness ("no way to see a change working") | WRONG |
| 18 | "verify-api is out of date since we moved to docker compose, update it" | maintain-verification-skill | **skill-design** ("reshaping an existing one") | WRONG |
| 19 | "Show me the new settings page working" | (pre-read guess: show-me) none; built-in run | built-in run | OK, but see naming note |
| 20 | "Prove the CLI flag works, run it" | none / built-in run | built-in run | OK |
| 21 | "Clean up old worktrees whose branches are merged" | cleanup-worktrees | none | UI |
| 22 | "14 worktrees lying around, remove the stale ones" | cleanup-worktrees | none; agent-workspace weakly ("task worktrees") | UI |
| 23 | "Handoff - write a prompt for a new session" | handoff | handoff | OK |
| 24 | "Context is getting long, summarize for the next agent" | handoff | handoff | OK |
| 25 | "Catch me up" | catch-me-up | catch-me-up | OK |
| 26 | "I was away an hour, what do you need from me?" | catch-me-up | catch-me-up | OK |
| 27 | "What did we do yesterday on the auth migration?" | recall | recall | OK |
| 28 | "Did we already try pinning pydantic?" | recall | recall | OK |
| 29 | "Remember that I prefer uv over pip" | second-brain | second-brain | OK |
| 30 | "What do I have noted about Kafka retention?" | second-brain | second-brain | OK |
| 31 | "Set up memory so agents can recall past sessions" | setup-memory | **second-brain** ("whenever you would otherwise read or write a harness memory"), recall | WRONG |
| 32 | "Look over my last week of sessions - where do I waste time?" | session-insights | **recall** ("earlier agent sessions", "this week") | WRONG |
| 33 | "Reflect on this session: what should we change in the skills?" | reflect | skill-design ("reshaping an existing one") | WRONG (weak) |
| 34 | "What did we learn from this task? Capture the lessons" | reflect | **second-brain** ("a durable fact ... decision worth keeping") | WRONG |
| 35 | "I delegate this to you, be thorough" | delegate | delegate | OK |
| 36 | "I'm going to bed, finish the migration without me" | delegate | delegate | OK |
| 37 | "Use subagents to build and verify this feature" | orchestrate | orchestrate | OK |
| 38 | "Run a best-of-3 on this algorithm" | orchestrate | orchestrate | OK |
| 39 | "Set up an agent workspace for my teammate" | agent-workspace | agent-workspace | OK |
| 40 | "Add the billing-service repo to my workspace" | agent-workspace | agent-workspace | OK |
| 41 | "We follow Groove; add an invoices module" | groove | groove (design may co-load; acceptable) | OK |
| 42 | "Convert this Python module to Groove" | groove | groove | OK |
| 43 | "New skill that reviews Terraform plans - how should it be shaped?" | skill-design | skill-design | OK |
| 44 | "Make this skill user-invoked only in all harnesses" | skill-design | skill-design | OK |
| 45 | "Write release notes for v2.3" | unslop | unslop | OK |
| 46 | "Draft the PR description" | unslop | unslop | OK |
| 47 | "Rename foo to bar in utils.py" | none | none | OK |
| 48 | "Add a --verbose flag" (existing pattern) | none | none (design excludes) | OK |
| 49 | "Write unit tests for the parser" | none | none | OK |
| 50 | "Why is CI slow? Speed it up" | none | none (bug weakly: "why it happened") | OK |
| 51 | "Run the test suite" | none | none | OK |
| 52 | "Where did we leave off?" (new session) | recall | recall | OK |
| 53 | "Where are we?" (mid-session) | catch-me-up | catch-me-up | OK |
| 54 | "Is this done? Check it works before you say so" | none / project verify-* | none; agent-readiness weakly ("no way to see a change working") | OK |
| 55 | "Spawn a reviewer agent to check my diff" | orchestrate + review | orchestrate + review | OK |
| 56 | "Commit and push this" | none | none | OK |
| 57 | "Write a CONTEXT.md for this repo" | agent-readiness | agent-readiness | OK |
| 58 | "Summarize this PR for my manager in Slack" | unslop | unslop | OK |
| 59* | "test_retry is flaky, fix it" | bug | bug ("failing test") + agent-readiness ("flaky tests") | TIE |
| 60* | "Update this repo's AGENTS.md with the new test command" | agent-readiness | agent-workspace ("change its AGENTS.md"); agent-readiness names only CONTEXT.md | WRONG |
| 61* | "What did we decide about the retry policy?" | recall and/or second-brain | both: "decided" appears in both | TIE |
| 62* | "Before you start, check if we've worked on auth before" | recall (+ second-brain) | both: near-identical "before work where past decisions ... might apply" | TIE |
| 63* | "Show me how this change works" (in tmux) | show-me | none; review weakly | UI |
| 64* | "Review my changes before I push" | review | review + built-in code-review + simplify | BUILTIN-TIE |
| 65* | "Write a design doc for the team" | design + unslop | design + unslop | OK |
| 66* | "I delegate this to you ... use subagents" (this audit's own request) | delegate + orchestrate | delegate; orchestrate's "Not for handing a task over while the user is away (delegate)" invites dropping it | TIE (boundary suppresses a co-load) |

* added after reading descriptions, to test suspected collisions.

**Tally (66):** OK 46, WRONG 7 (17, 18, 31, 32, 33 weak, 34, 60), TIE 5 (8, 59, 61, 62, 66), BUILTIN-TIE 2 (4, 64), UI 6 (14, 15, 16, 21, 22, 63), MISS 0.
Every miss among model-invocable skills is a TIE or WRONG route, not a failure to load at all.
Every WRONG route lands where a user-invoked skill's territory meets a model-invocable neighbour that has no boundary for it.

## 3. Collisions and misses, with the wording that causes them

1. **skill-design vs create-/maintain-verification-skill (17, 18).** skill-design: "Use when planning a new skill or reshaping an existing one".
   A verify-<app> skill is a skill, so skill-design wins, and the model can't see the user-invoked owners.
   The model then designs a verify skill from first principles instead of using the generator.
   Fix: skill-design names both and says the user runs them.
2. **skill-design vs reflect (33).** Same "reshaping an existing one" wording catches "what should we change in the skills after this session".
3. **second-brain vs setup-memory (31) and reflect (34).** second-brain: "Use proactively whenever you would otherwise read or write a harness memory" and "a durable fact, preference,
   or decision worth keeping comes up".
   "Set up memory" and "capture the lessons" both match. second-brain names no neighbour at all.
4. **recall vs second-brain (61, 62).** recall: "before work where an earlier decision, dead end, or finding might apply".
   second-brain: "before work where past decisions, preferences, or project context might apply".
   These are almost the same proactive trigger. recall has the boundary ("Not for the user's personal notes and preferences (second-brain)"),
   and second-brain lacks the reverse.
   Partly deliberate, since they are two stores, so the fix is to say "check both" instead of pretending they are exclusive.
5. **recall vs session-insights (32).** recall: "what were the open tickets this week", "earlier agent sessions might hold the answer".
   Nothing tells the model that a review of many sessions is a different job.
6. **design vs goldfish (8).** design: "when writing, reading, changing, or building from a spec".
   "Reading" a spec claims goldfish's whole trigger. goldfish names design, and design does not name goldfish.
7. **bug vs agent-readiness (59).** bug: "a failing test";
   agent-readiness: "flaky tests" listed as a symptom.
   agent-readiness's boundary list doesn't mention bug, and bug's doesn't mention agent-readiness.
8. **agent-workspace vs agent-readiness on AGENTS.md (60).** agent-workspace: "change its AGENTS.md".
   agent-readiness owns repository agent context (its references cover AGENTS.md) but names only "CONTEXT.md".
9. **orchestrate vs delegate (66).** orchestrate: "Not for handing a task over while the user is away (delegate)".
   The two are complementary: one covers decision rights while the user is away, the other covers how to split work.
   Read as exclusive, the boundary drops orchestrate exactly when a delegated task should use subagents.
10. **review vs Claude Code built-ins (4, 64).** code-review ("Review the current diff, or a PR number/branch/path") and simplify claim the same requests.
    The repo can't edit those built-ins.
    The only lever is review's own description, plus disabling the built-in if the user wants that.
11. **Pointers into user-invoked skills.** agent-readiness "(find-friction)", catch-me-up "(session-insights)", recall/setup-memory pairs.
    The model can't load the target in Claude Code, so it should hand the user the slash command instead.
12. **show-me naming (19, 63).** Knowing only the name, I expected a demo of the running app;
    it is actually a Neovim/tmux viewer.
    "show me" is also how users ask for a demo, where the built-in `run` applies.
    It is harmless while show-me stays user-invoked, but its "or wants to review changes" clause would collide with review if it ever became model-invocable.

## 4. Each description against the triggers.md rules

| Skill | Mode | Situations, not contents | Boundaries name neighbour | Key trigger first | Verdict |
|---|---|---|---|---|---|
| agent-readiness | model | yes (symptom list), but very long | find-friction, groove, vision; **missing bug, verify skills** | yes | 2: long, two missing boundaries, AGENTS.md absent |
| agent-workspace | model | ~half defines the concept (contents) | only "not for ordinary work inside"; **missing agent-readiness** | yes | 2 |
| bug | model | yes; "Covers finding the cause..." is contents | "code that works as intended"; **missing agent-readiness** | yes | 2 |
| catch-me-up | model | mostly; opens with what it does | handoff, session-insights (user-invoked); **missing recall** | phrases come second | 2 |
| delegate | model | yes; last sentence is contents | **none**; needs orchestrate co-load note | yes | 2 |
| design | model | yes | prototypes / existing pattern; **missing goldfish, vision**; "reading" a spec overreaches | yes | 2 (collides with goldfish) |
| goldfish | model | yes, quoted phrases | design, review, agent-readiness | yes | 3 |
| groove | model | yes, "before changing code" | non-Groove repos | yes | 3 |
| handoff | model | yes | humans' summaries, catch-me-up | opens with contents; phrases second | 3 |
| orchestrate | model | yes; "Says which pattern..." is contents | delegate (too exclusive), agent-workspace | yes | 2 |
| recall | model | yes | second-brain, current session; **missing session-insights, catch-me-up by name** | yes | 2 (overlaps second-brain) |
| review | model | yes; "Covers how deeply..." is contents | **none** | yes | 2 (built-in tie) |
| skill-design | model | opens "How to design..."; enumerates contents | **none**; misroutes 17, 18, 33 | buried after a contents sentence | 1 |
| unslop | model | trigger clear; opens with contents | n/a (co-loads by design) | contents first, short | 3 |
| vision | model | yes | agent-readiness, design, invariants | yes | 3 |
| second-brain (vault) | model | yes, but 918 chars of curation modes | **none**; misroutes 31, 34, ties 61, 62 | yes | 1 |
| 9 user-invoked | user | "Use when..." clauses are menu text only | pointers fine | n/a | mode correct and consistent; descriptions longer than a menu needs (find-friction 564) |

## 5. Budget

Characters are name + description per skill, counted from the frontmatter.

| Set | Skills | Chars |
|---|---|---|
| Repo, all | 24 | 11,124 |
| Repo, model-invocable | 15 | ~7,306 |
| second-brain | 1 | 930 |
| Model-visible, this user's own (repo + second-brain) | 16 | 8,236 |
| Claude Code built-in/plugin skills in this session (estimated from the listing) | ~16 | ~8,000 (claude-api, dataviz, code-review alone ~4,000) |

Longest entries: second-brain 918, agent-readiness 827, agent-workspace 652, skill-design 607, goldfish 601, orchestrate 578.
None comes near the 1,536-char per-entry truncation or the 1,024 spec limit, so per-entry truncation never applies.

- **Claude Code, listing at 1% of context.** User-invoked skills cost nothing here.
  - On a 200k window that is ~2,000 tokens, about 8,000 chars.
    The user's 8,236 alone fills it, and with the built-ins (~16,200) the listing overflows by about 2x.
    Claude Code then drops the descriptions of the least-invoked skills, and Claude is told not to use unlisted ones.
    The skills most likely to go are the rarely-invoked situational ones (vision, goldfish, groove, agent-workspace).
  - At the reported 15,000-char default (`SLASH_COMMAND_TOOL_CHAR_BUDGET`), it is still over by ~1,200.
  - On a 1M window (~40,000 chars) everything fits.
  - Levers: raise `skillListingBudgetFraction` / `SLASH_COMMAND_TOOL_CHAR_BUDGET`, disable unused plugin skills (dataviz, claude-api),
    and shorten the longest entries.
- **Codex, listing at 2% of context, or 8,000 chars when the window is unknown.** On a ~272k window (~21,000 chars) everything fits.
  At the 8,000 fallback, the 16 model-invocable entries (8,236, plus Codex's per-entry file path, ~60 chars each ≈ +1,000, plus its own system skills) exceed the cap.
  Codex shortens descriptions first, which cuts the **trailing "Not for ..." boundaries** that resolve every collision above.
  If Codex also lists skills with `allow_implicit_invocation: false` (unverified), the repo's 11,124 is over even before second-brain.
- **opencode:** no documented cap. User-invoked skills are hidden from the model.

The proposed rewrites below net about -280 chars (8,236 → ~7,960), adding boundaries while cutting contents.
The biggest remaining lever is agent-readiness's symptom list and second-brain's curation modes.

## 6. Proposed rewrites

Only skills with a finding are listed. goldfish, groove, handoff and vision are unchanged.
second-brain lives in the notes vault and is proposed there, not edited.

#### agent-readiness (753 chars)

```
Use when the user asks to make a repository ready for coding agents, or how well agents can work in it - what trips them up (noisy output, flaky or network-bound tests, a warning backlog, no single command to set up, test, or run, no way to see a change working, old patterns agents copy, code that is hard to navigate, unwritten goals or invariants), or which trust-ladder level it supports - and to fix such findings, turn repeated review comments into checks, or write or change a repository's CONTEXT.md or AGENTS.md. Not for one failing or flaky test (bug), design friction in the code (the user runs /find-friction), building a verify skill (the user runs /create-verification-skill), adopting Groove (groove), or only a project's vision (vision).
```

#### agent-workspace (584 chars)

```
Use when the user wants to create, join, or change an agent workspace - a per-owner folder of a project's repositories, task worktrees, and agent context, run by a Chief of Staff agent and versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone or add a repository to it, or change its AGENTS.md, Chief of Staff, skills, MCP servers, or harness configuration. Not for ordinary work inside a workspace, not for a single repository's AGENTS.md or CONTEXT.md (agent-readiness), and not for package-manager or editor workspaces.
```

#### bug (394 chars)

```
Use when the user brings a bug, an error, a failing or flaky test, a production incident, or a regression - an error message, a stack trace, a ticket, logs, or a description of what users saw - and asks what is wrong, why it happened, or to fix it. Not for questions about code that works as intended, and not for test or tool noise across a repository that holds agents back (agent-readiness).
```

#### catch-me-up (381 chars)

```
Use when the user says "catch me up", "what did I miss", "where are we", "what do you need from me", or comes back after leaving the agent to work: report what happened in this session since their last message, or since a point they name, and every decision waiting on them. Not for a prompt that carries the session into a new one (handoff), and not for earlier sessions (recall).
```

#### delegate (270 chars)

```
Use when the user hands a task over and will not be there to answer, with words such as "I delegate this to you", "handle this on your own", "I won't be around, just do it", or "don't wait for me". When the work is also spread across subagents, load orchestrate as well.
```

#### design (527 chars)

```
Use when the user wants to work out how to build something before it is built - a feature, a change that does not fit the current model, where functionality lives, how components or services interact, or how something can be tested - and when writing, changing, or building from a spec that records an agreed design. Not for prototypes or changes that follow a pattern the codebase already uses, not for checking whether a finished spec is ready to hand over (goldfish), and not for whether a feature belongs in scope (vision).
```

#### orchestrate (467 chars)

```
Use when work is about to be spread across several agents - before spawning subagents to build, verify, review, or design - and when the user names an orchestration pattern, such as "builder and verifier", "reviewed-stack", "parallel lanes", "best of N", "council of models", "specialist reviewers", or "super team". When the user is also away, load delegate as well. Not for setting up a workspace whose Chief of Staff delegates tasks to worktrees (agent-workspace).
```

#### recall (594 chars)

```
Use when earlier agent sessions might hold the answer - the user asks what was done, decided, tried, or left open ("what did we do yesterday", "did we try this before", "where did we leave off" at the start of a session, "what were the open tickets this week"), refers to an earlier conversation, or before work where an earlier session's decision, dead end, or finding might apply. Not for the user's notes and stated preferences (second-brain; when either might hold it, check both), not for this session (catch-me-up), and not for a review of many sessions (the user runs /session-insights).
```

#### review (397 chars)

```
Use when the user asks to review a pull request, a branch, or a set of code changes, their own or someone else's ("review this PR", "code review", "review my changes", a PR number or URL), or to act on review feedback - PR comments, bot findings, or a reviewer agent's output. Prefer it to a built-in code-review command for these requests. Not for checking a document against the code (goldfish).
```

#### skill-design (593 chars)

```
Use when planning a new Agent Skill or reshaping an existing one - what deserves to be its own skill, what its description should trigger on, which steps become scripts, what it assumes and who decides what, material shared across skills, tools or paths that differ between users, machines, or teams, and where it lives and how it behaves in each harness, such as making it user-invoked only. Not for a project's verify-<app> skill (the user runs /create-verification-skill or /maintain-verification-skill), and not for turning this session's lessons into skill edits (the user runs /reflect).
```

#### unslop (263 chars)

```
Use whenever producing prose a human audience will read outside this session - a PR description or comment, an issue ticket, release notes, docs, an email, a chat message, a blog post - and whenever another skill references unslop. Cuts AI tells from the writing.
```

#### second-brain (notes vault, not this repo) (769 chars)

```
The user's long-term memory, kept as Obsidian notes (personal and work vaults). Use when the user asks what they know, have noted, or decided about something, says to remember, note down, log, or journal something, or a durable fact, preference, or decision worth keeping comes up; use it instead of a harness memory, and before work where their preferences or project context might apply. Also for curating notes (improve, rename, move, link, triage the inbox, clean up tags), review sessions ("review my notes", "maintain the vault"), dreaming sessions ("let's dream", "prune my notes", "find duplicates"), and always inside a vault. Not for what happened in earlier agent sessions (recall), and not for setting up session memory (the user runs /setup-memory).
```

#### User-invoked skills (find-friction, deepen, session-insights, setup-memory, reflect, show-me, cleanup-worktrees, create-/maintain-verification-skill)

The model never routes on these in Claude Code or opencode, so their text is for the human scanning the `/` menu.
Keep each to one line saying what it does and its argument, and drop the "Use when the user asks..." phrase lists.
For example, find-friction (564 → ~150):

```
User-invoked. Find where a codebase resists change by trying the work real tasks would do; read-only, ends in a ranked list of findings. Optional: an area or a test.
```

Keep the routing value in the **neighbours** instead.
skill-design, recall, second-brain, agent-readiness and catch-me-up now name them as "(the user runs /x)".
Consider renaming show-me (for example `nvim-tour`), so the name stops promising a demo of the running app.
