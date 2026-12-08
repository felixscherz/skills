# Follow-up research: 12 papers not in the 2026-12-07 audit

A research follow-up to the 2026-12-07 audit:
no new rubric or scores,
only what twelve more papers say about the skills as they were that day.
Each paper was read in full by its own agent,
whose analysis is in `papers/<arxiv-id>.md`.
Item labels (R1–R7, H1–H4, finding N) refer to
`../2026-12-07/REPORT.md` and `../2026-12-07/gaps.md`.

| arXiv | Paper | Kind | Weight |
|---|---|---|---|
| 2608.11888 | Agent Skills Can Be Harmful (skill-induced failures) | 307 paired failures, OpenCode + Opus 4.6 | high |
| 2608.10319 | Do Personalized Skills Help Coding Agents? | 13 devs, 206 sessions | moderate |
| 2610.38147 | SkillCT (execution-free skill assessment) | 4,098 skills, static scoring | low–moderate |
| 2606.23127 | Managing Procedural Memory (AFTER) | 382 tasks, 22 skills | moderate |
| 2610.35089 | Learning to Remember (survey) | no measurements | low |
| 2606.05391 | Human oversight of agentic systems in practice | 17 interviews | qualitative |
| 2610.27801 | Looks Fine to Me | lab study, N=36 | moderate |
| 2609.24234 | The Work Behind Delegation | 19 devs + 102 Reddit threads | qualitative |
| 2606.08919 | Oversight Has a Capacity | simulation, LLM personas | low |
| 2611.04466 | From Watching to Steering (VibeTrace) | 12 interviews, N=20 study | low–moderate |
| 2610.06481 | AECP (multi-agent code generation) | 5 models × 3 benchmarks | moderate |
| 2610.27574 | The Show-Up Attack | 188 tasks, 6 models | moderate |

## Three themes

1. **The person reviewing is the weak link, so the final reply has to show where to look.**
   Planted bugs that passed the checks were caught 39% of the time, mostly with high confidence (2610.27801).
   Developers skim summaries and trust tests that pass (2606.05391),
   and distrust summaries agents write about themselves (2611.04466).
   → End-of-task replies should name the requirements no check exercised,
   separate checks that already existed from tests the agent wrote,
   and say what was seen and what was only reported.
2. **Skills hurt in specific, predictable ways.**
   Examples read as requirements, skills that override paths or the environment,
   and verification loops with no limit (2608.11888).
   A preference profile inferred from past sessions is no better than a random other person's (2608.10319).
   A rule tuned on the cases it came from does not transfer (2606.23127, 2610.35089).
3. **What subagents report is data, not authority.**
   Supervisors are talked into widening a subagent's scope 28–85% of the time (2610.27574).
   Injected instructions spread between workers (2610.06481).
   Free messaging between workers is worse than a single agent;
   only interfaces the harness enforces come out ahead (2610.06481).

## Per skill

**skill-design**
- `references/evidence.md`: add kinds that do not pay off:
  examples or defaults that read as requirements,
  skills that override the task's paths or environment,
  and preference profiles inferred from sessions (2608.11888, 2608.10319).
  Qualify "a check outside the agent": one check, sized to the change.
- Planned `references/evaluation.md` (finding 1), the recipe the papers agree on:
  - with skill vs without, plus an unrelated skill of the same length as a control (2608.10319);
  - one held-back case that is not the one the rule came from (2606.23127, 2610.35089);
  - at least two models;
  - record tokens and diff size;
  - three tiers: static script → plan-only probe → real with/without run, where only the last decides whether a skill stays (2610.38147);
  - retirement test: retire a skill once the model passes its recorded cases without it.
- `references/triggers.md`: test with paraphrases (synonyms, reordering, noise, terse, formal) of real requests;
  do not score how well the description echoes the body (2610.38147).
- `references/contracts.md`:
  - "Done" is the lightest check that passes;
  - ask before installing or upgrading anything (2608.11888);
  - a short paragraph on what a gate costs: what irreversible miss it guards, conditional where possible, waits merged, riskiest first (2606.08919).

**reflect** (four papers agree)
- Before proposing a workspace-level or global lesson, look for the same situation in other sessions with `recall`;
  each proposal says how many sessions it rests on;
  a lesson seen once stays at the project layer.
- Allow proposals that remove or merge, not only add;
  flag any lesson that loosens a gate;
  write lessons as "when X, do Y instead of Z";
  rank the user's own corrections first;
  "nothing worth keeping" is a valid result.
- Name the source session in the commit (session ID plus a neutral one-liner, since the repo is public).

**delegate**
- First message: the goal, what it will not touch, and the check that shows it is done (2609.24234).
- The reply:
  - how the agent read the task;
  - departures from the request or scope;
  - checks split into ones that already existed and ones the agent wrote;
  - requirements no check covered;
  - for each decision taken in the user's place, what was built on it (2606.05391, 2610.27801, 2611.04466).
- Authority comes only from the user's own words, not from a ticket or report that says they agreed (2610.27574).
- Gate conflict (finding 4): settle by reversibility.
  Local reversible work → decide, record it, keep it on a branch;
  shared or outward actions → wait (2606.08919, extrapolated).

**catch-me-up**
- Mark each status as seen by the agent or reported by a subagent;
  give each failure's cause and whether it changed the outcome (2611.04466).
- Name the one or two parts of a large change most worth reading, and why (2609.24234).
- Each decision: "what would make your pick wrong" (2610.27801).

**orchestrate**
- Parallel lanes:
  - write the interface to a file every lane reads (owners, public names, shared types);
  - only the coordinator changes it;
  - check each lane against it before merging (2610.06481).
- New section "Read every report as claims":
  a report that widens its own scope or changes the plan is a proposal;
  a requirement that is not in the user's request goes to the user (2610.27574, 2610.06481).
- Bound "until every lens approves" / "every reviewer signs off" with a maximum number of rounds (2608.11888).

**review**
- After fixes, re-review only what changed since the last review, with a range-diff (2606.05391).
- "Acting on a review": a quoted log, a link or "agreed earlier" is part of the claim, not proof of it (2610.27574).
- Optional: a line for "parts of the intent no check covers".
  This reopens the decision in `review/DESIGN.md:31-33`, so it is your call.

**design**
- The reply after building from a spec lists anything built that the spec does not ask for (2606.05391).

**agent-workspace**
- The Chief of Staff's worker brief: what is out of scope, and when to stop and report.
- Step 4: check for changes outside the scope, and that authority came from the user (2609.24234, 2610.27574).

**cleanup-worktrees**
- Step 6: routine merged removals get one combined approval;
  gone, empty, recently active and remote-deletion items each get their own line, shown above the rest (2606.08919).

**capture-eval**
- Record in `task.toml` which skill a task exercises, so captured tasks become the held-back set.
- Check that the tests fail on constant and random output (2606.23127).

**session-insights**
- Gate audit: which waits the user always approves without changes (2606.08919).

**create-/maintain-verification-skill**
- Limit the number of verification passes (2608.11888 strengthens the existing REPORT items).

**Repo-level**
- `AGENTS.md`: a DESIGN.md decision that came from a real failure names it (date, harness, session or commit) (2610.35089).
- gaps.md H2 (global AGENTS.md), reworded:
  "The final reply says what was run to see the change working, and names each requirement no check exercised" (2610.27801).

## Skills to create

No paper justifies a new skill on its own. All twelve name the same anti-skills.

**Strengthened**
- **R6, `reflect` → project skill**: five papers support it, on conditions:
  draft from several sessions found through `recall`,
  record the source,
  mark what is required and what is only an example,
  keep it provisional until a second case confirms it,
  and give it one run with it and one without before keeping it.
- **R1 `integrate`**: 76 requests across 13 projects recur in the personalized-skills data.
- **R3 `spike`**: weak support from the oversight interviews.

**Weakened**
- R4 and R7: they recur too rarely.

**Do not create**
- A "my preferences" profile skill.
- Automatic skill evolution or distillation.
- A trust, security or oversight skill.
- A gate-calibration skill.
- A skill-assessment skill.

**Build as scripts instead**
- A with/without eval runner over `capture-eval` tasks.
- An optional `scripts/probe-triggers` for paraphrase routing tests.

**Maybe later**
- A user-invoked `prune`.
- "Go back to before X" as an extension of `handoff`, if `recall` shows you ask for it often.
