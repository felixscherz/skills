# Gap analysis: what kinds of skills are missing

Scope: which kinds of skill the repository lacks, judged against `docs/vision.md`, `CONTEXT.md`, `skills/skill-design/references/durability.md`,
and the decisions recorded in each skill's `DESIGN.md`.
Scoring the existing skills is out of scope here.

## 1. Evidence base

**Research.** I used:
- the practitioner taxonomy (29 types, research-practitioners.md §3–4);
- the academic evidence on which types pay off (research-papers.md §6);
- the vendor lists and the "which mechanism" guidance (research-vendor.md §9, §13);
- the value tiers in rubric.md.

**The user's own sessions.** Everything was read locally and nothing was sent out.

| Store | Period covered | User messages kept | Projects |
|---|---|---|---|
| Claude Code (`~/.claude/projects`, main threads only) | 2026-11 → 2026-12 | 931 | 31 |
| opencode (`opencode.db`, top-level sessions) | 2026-06 → 2026-09-24 | 791 | ~35 |
| Codex (`~/.codex/sessions`) | → 2026-09-24 | 543 | ~15 |

That is 2,265 messages in total.

Method:
- Ran keyword theme counts over the user messages, then read samples for each theme.
- Counted skill loads per harness.
- Read the git history of skills retired from this repository and from `.dotfiles`.

Caveats:
- Claude Code keeps only Nov–Dec.
- opencode and Codex stopped on 2026-09-24, which looks like a switch of harness.
- Most work-client evidence is therefore older than the current skill set.

Skill loads are telling.
- **opencode:** the most-loaded skills were project-local ones:
  - a work project's Python conventions, 31
  - a work project's domain calculations, 16
  - a work project's data migration, 6
  - a teacher skill in a learning project, 5
  - a work service's API, 4
  - an open-source project's contribution guide, 3
- **Claude Code:** the most-loaded skills were:
  - engineering 62
  - second-brain 60
  - author-skill 46
  - groove 21

The new way-of-working skills (bug, review, design, …) are days old and barely show up yet.

**Skills installed outside the repo:**
- `second-brain` (the user's notes) covers memory and notes.
- Claude Code built-ins cover some types, but only in Claude Code:
  - `code-review`
  - `security-review`
  - `ship`
  - `steward`
  - `run`
  - `simplify`

  The vision requires skills to work in opencode and Codex too, so a gap that only a Claude Code built-in covers is at best partly covered.

## 2. Coverage map

Taxonomy numbers follow research-practitioners.md §3.
V = vendor categories (research-vendor.md §13).

| # | Type | Coverage | By |
|---|---|---|---|
| 1 | Alignment / requirements interview | Covered | `design` (requirements asked once, failure path pushed), `vision` (non-goals first) |
| 2 | Spec / ADR / glossary | Partial | Spec: `design`. Glossary: `docs/ideas/`. Decision log / devlog: none (see R5) |
| 3 | Planning / task breakdown | Not covered, **deliberately** | `design/DESIGN.md` leaves out implementation plans; `to-tickets` and `batch-implement` retired 2026-09-21 |
| 4 | Plan execution / subagents | Covered | `orchestrate`, `agent-workspace`, `delegate` |
| 5 | TDD | Partial (gate only) | `bug` (failing test first); the rest is craft |
| 6 | Debugging / diagnosis | Covered | `bug` |
| 7 | Verification before done | Partial | `create-`/`maintain-verification-skill`, `bug`, `design` (a check per normative requirement), `orchestrate` builder/verifier. Missing: an evidence-of-done line for ordinary work (see H2) |
| 8 | Browser / UI testing | Partial | Project-local `verify-<app>` from `create-verification-skill`; the `run` built-in (Claude Code only) |
| 9 | Code review | Covered | `review` (and the `code-review` built-in) |
| 10 | Receiving review | Covered | `review` › Acting on a review |
| 11 | Security review | Not covered | `security-review` built-in only (Claude Code) |
| 12 | Architecture improvement | Covered | `deepen`, `find-friction`, `groove` |
| 13 | Git workflow / finishing a branch | Partial | `cleanup-worktrees`; "Integrate a finished change" is only in this repo's `AGENTS.md` (see R1) |
| 14 | CI/CD, PR babysitting | Partial | `review` (bot findings); `steward` and `ship` (Claude Code only) (see R7) |
| 15 | Incident runbooks, logs and metrics | Partial | `bug` covers production incidents; runbooks are environment-specific (project skills for a work project's dashboards) |
| 16 | Library / API / internal-tool reference | Covered at the project layer | Project skills for a codebase's conventions, a service's API, and an open-source project's contribution steps; `skill-design` and `reflect` for writing them (see R6) |
| 17 | Scaffolding / templates | Not covered | Project-specific |
| 18 | Migrations / upgrades | Not covered | Project-specific (a project skill exists for one migration) |
| 19 | Frontend design taste | Not covered | Craft |
| 20 | Performance, accessibility, observability | Not covered | Craft |
| 21 | Context: handoff, memory, recall | Covered | `handoff`, `catch-me-up`, `recall`, `setup-memory`, `second-brain` |
| 22 | Issue triage | Partial | Ranked findings in `find-friction` and `agent-readiness`; the Chief of Staff in `agent-workspace` |
| 23 | Research / prototype / spike | Not covered | `design/DESIGN.md` leaves out prototypes (see R3) |
| 24 | Meta: skill writing, evals, retros | Mostly covered | `skill-design`, `reflect`, `session-insights`. Skill evals: benchmark skills retired 2026-12-04 (see H4) |
| 25 | Router / using-skills | Excluded | Vision trade-off: "small skills over one that routes" |
| 26 | Session safety modes / guardrails | Partial | `delegate` › What still waits; no hook (see H1, H3) |
| 27 | Teaching the human | Partial | `show-me` (walkthroughs, tmux only); `pair-program` retired 2026-11-03; one teacher skill exists, local to a learning project (see R2) |
| 28 | Writing for humans / anti-slop | Covered | `unslop` |
| 29 | Escalating decisions to the human | Covered | `delegate`, `catch-me-up`, `design` |
| V | Data fetching and analysis, infrastructure ops, business automation | Partial | Environment-specific (project skills for dashboards, time tracking and timesheets); `delegate` gates shared-environment changes only when work is delegated |

## 3. Recommended new skills and extensions, ranked

How the list is ranked:
- (a) evidence from research;
- (b) evidence that the situation recurs in the user's own sessions;
- (c) fit with the vision: a gate, an output shape, or a named workflow, with no craft.

### R1. `integrate`: a named workflow for finishing a branch (new, user-invoked)

**When it triggers:**
- the user says "integrate", "merge to main", or "commit, push and update";
- or work is committed and verified, and the agent is about to offer to integrate.

**What it holds:**
- **Gate.** Offer, then wait.
  The word "integrate" (or the like) is the yes.
  Never integrate without it.
- **Default procedure:**
  1. Pull `main`.
  2. Fast-forward only, and stop and report when that is not possible.
  3. Push.
  4. Delete the branch and its worktree.
  5. Run the repository's post-integration step.

  The repository's `AGENTS.md` supplies its target (PR versus direct to `main`) and its post-step (`npx skills update`, rebuilding a tool, reloading tmux).
  The skill holds none of that.
- **Report shape:**
  - what was pushed (commits and remote);
  - what was installed or deployed;
  - what was left behind, and why.

**Research evidence:**
- Superpowers `finishing-a-development-branch` and Pocock `pr` (practitioners #13);
- repo-workflow alignment is Tier B (Ehsani: rejected agent PRs don't match the repo's workflow);
- the vendor build-up rule: "You keep typing the same prompt to start a task → user-invocable skill" (research-vendor.md §9).

**Evidence that it recurs:** the strongest of any gap.
- 76 user messages across 13 projects ask to merge to `main`, commit and push, then update what is installed:
  40 in this repository,
  9 in the next one,
  and 4 or fewer in each of the rest.
- The user already uses the word "integrate" for it.
- They asked for this procedure to be formalised, but only in this repository's `AGENTS.md`.
- In other repositories they keep restating it,
  asking the agent to merge to `main` or checking whether it did.

**Fit with the vision:**
- Good: a named workflow in the user's vocabulary, plus a gate and an output shape.
- The risk is the "codebase conventions" non-goal.
  Keep the target and the post-steps in each repository, and keep only the gate, the fast-forward default and the report in the skill.
- It overlaps `cleanup-worktrees`, so decide whether `integrate` calls it or absorbs its deletion step.
- The cheaper alternative is one line in the global `AGENTS.md`.
  That loses the named trigger and the report shape.

### R2. `teach`: a learning mode where the user writes the code (new, user-invoked)

**When it triggers:** "teach me", "I want to learn X", "act as a teacher", "let me implement it myself", "quiz me", "give me exercises".

**What it holds:**
- **Gate.** The agent does not write the code the user is learning to write.
  It gives an exercise, waits, then checks the user's attempt.
  It explains when asked, and answers only what was asked.
- **Output shape:**
  - each lesson ends with what was covered, the open questions, and the next lesson;
  - this is written where the next session finds it, so a lesson can span sessions;
  - quiz and review notes on request.

**Research evidence:**
- Pocock `teach` (1.0M installs) and `wait-what` (practitioners #27, ●●);
- S37 on skill decay in developers who delegate everything.

**Evidence that it recurs:**
- In a learning project, 41 messages ask the agent to act as a teacher:
  set exercises, lay out a curriculum,
  and plan the next lesson so it continues in a new session.
  The user built a project-local teacher skill there (loaded 5 times) and a teacher agent.
- In a coding challenge, the user wrote the code themselves
  and asked for write-ups of what to implement,
  walk-throughs of the hard parts,
  explanations of single expressions,
  quiz notes, and a study plan.
- Elsewhere: onboarding onto an open-source project's contributions, and learning a research topic.
- 81 messages across 26 projects ask the agent to explain how something works or walk through it.

**Fit with the vision:**
- A gate about the user, not craft: who types the code is the user's decision.
- **Ask the user first.**
  `pair-program`, where the agent drives, was retired on 2026-11-03.
  `teach` is the reverse role, but the retirement may reflect a wider choice.
- `show-me` covers the "show it in context" part and should stay separate.

### R3. `spike`: a throwaway experiment that ends in findings (new, user-invoked)

**When it triggers:** "build a POC", "let's experiment", "prototype this", "is X possible?", "spike".

**What it holds:**
- **Gate.**
  - The work lives in `experiments/` or a throwaway worktree.
  - The question and the scope are agreed up front.
  - The code is not merged as product code.
    Promoting anything from it goes through `design`.
- **Output shape, a findings report:**
  - the question;
  - the answer and the evidence (what ran, what it showed);
  - what it changes in the design or vision;
  - what is still unknown;
  - offered as a devlog entry.

**Research evidence:**
- Pocock `prototype` (1.2M installs);
- research and spike workflows (practitioners #23, ●●);
- spike-first (S23);
- validating premises early targets the top failure class: epistemic errors are 57.9% of decisive errors, false premises 30.7% (research-papers.md §4).

**Evidence that it recurs, in about 8 projects:**
- In one project the user had a proof of concept built in `experiments/`,
  moved it apart from the product code,
  asked what it taught about the design and vision,
  and had those findings recorded in the devlog and then the vision.
- Proofs of concept in about seven other projects,
  personal and work,
  each a small experiment to see whether something works.

**Fit with the vision:**
- A named workflow with an output shape that feeds `design` and `vision`.
- **This touches a recorded decision.**
  `design/DESIGN.md` leaves prototypes out, because "a prototype suspends the design gate".
  A separate skill makes that suspension explicit and bounded rather than putting it back into `design`.
  The user should confirm this reading.

### R4. Extend `design`: tests the user accepted are the spec

**When it triggers:** the user writes tests together with the agent, or accepts tests, before the implementation.

**What it holds:**
- **Gate.** Tests the user accepted are normative, like `NORMATIVE` spec parts.
  The builder does not edit them.
  When a test looks wrong, the builder stops and brings it back to the user instead.
- **Report shape:** each accepted test passes, or comes back with a reason.

**Research evidence:**
- Spec adherence is Tier A (SkillForgeBench: scores collapse under strict requirements).
- 80.2% of agent test patches have weak or no assertion signal (All Smoke, No Alarm).
- Agents rarely modify existing tests (Milanese), but when they do it is the bent-test risk that `review` already blocks.

**Evidence that it recurs:**
- In a work project the user wrote tests together with the agent to agree on the behaviour,
  then told it to run an integration test and never edit that test.
- In a coding challenge, expectations were pinned with tests written before the implementation, step by step.
- In an open-source project the user asked for a test first, and to see it fail.

**Fit with the vision:**
- A small gate inside an existing skill's trigger ("building from a spec").
- It is not TDD craft.

### R5. Devlog: decisions and limits recorded as they are settled (extension, not a new skill)

**When it triggers:** a decision, rejected alternative, limit or open question is settled in a session, in a project that keeps a devlog.

**What it holds:**
- **Output shape** of an entry:
  - decision;
  - rationale;
  - the main alternative;
  - open questions.
- Recorded when the decision is made, without being asked.

**Evidence that it recurs:**
- About 55 requests to write something down in a devlog or journal,
  most of them in three projects (19, 10 and 6), one of them this repository.
- The user repeatedly asks whether ideas have reached the devlog yet,
  which shows they expect agents to record without being asked.

**Research evidence:**
- ADRs and design records (practitioners #2, ●●●);
- the learning-from-failure loop is Tier B.

**Fit with the vision:**
- Where the devlog lives is a codebase convention, so it belongs in each project's `AGENTS.md`: "record settled decisions and limits in docs/devlog/".
- The entry shape can be the output of R3 `spike`, and an optional line in `design`.
- I recommend against a standalone skill: without a named trigger it would act as an always-on rule.

### R6. Extend `reflect`: turn a finished task into a project skill

**When it triggers:** "with what you learned, create a skill for X", or after a task the user expects to repeat.

**What it holds:**
- A mode that turns the session's hard-won environment knowledge into a project-layer skill draft, which the user approves:
  - the commands that worked;
  - the quirks of the API or data;
  - the gotchas.
- It reuses `reflect`'s layer picking and approval gate.

**Research evidence:**
- Environment-specific knowledge with scripts is Tier A.
- Skills distilled from real sessions with human correction help.
  Self-generated skills written up front do not: −8 to −11.5 pp in SkillsBench (S30, S33).
- "Gotchas" sections are the highest-value content (research-vendor.md §4).

**Evidence that it recurs:**
- In a work project, the user asked for a new skill distilled from what the session had learned about a live service's API.
- At least four more project-local skills came about the same way:
  for domain calculations, adding a lint rule, cutting a release, and teaching.
- Project-local skills dominate opencode's skill loads.

**Fit with the vision:**
- It sits inside `reflect`'s existing scope, which already covers the project layer and allows "propose a new skill… for a situation that recurs".
- It is a small extension, not a new skill.

### R7. A portable PR-watch / CI-fix workflow (new, low priority)

**When it triggers:** "CI failed", "fix the failing checks on this stack", "watch this PR".

**What it holds:**
- **Gate:**
  - never merge;
  - what may be pushed;
  - when to stop and ask, for example a failure outside the change or a flaky test.
- **Report shape:** each check, with its status, cause and fix.
- How to fix CI is left out, since that is craft.

**Research evidence:**
- Anthropic's internal `babysit-pr` category and OpenAI's `gh-fix-ci` (research-vendor.md §13);
- Ehsani: rejected agent PRs often fail CI.

**Evidence that it recurs:**
- In one project, CI or release failures three times.
- In a work project, a large stack of PRs with failing CI,
  and static-analysis findings to fix.
- All of this is in opencode or Codex, where the `steward` built-in does not exist.
- All of it is from before 2026-09-24.

**Fit with the vision:**
- A gate plus a report, which fits.
- It is low priority because the current harness (Claude Code) has `steward` and `ship`.
- Revisit if PR-based work in opencode or Codex resumes.

## 4. Gaps better solved without a skill

**H1. Outward actions outside delegation.**
- **Evidence:** the user stopped agents from pushing too early,
  from filing an issue on their behalf,
  and from cutting a release they wanted to cut themselves.
- `delegate` covers this only when the work is handed over.
- **Fix:**
  - one line in the global `AGENTS.md`: nothing pushed, posted, filed or released without a go-ahead;
  - plus `ask` permission rules for `git push`, `gh pr create`, `gh issue create` and `glab mr create`.
- **Why not a skill:** "Markdown is advice, not enforcement" (research-papers.md §5.9;
  research-vendor.md §9: "If something has to happen every time, make it a hook").

**H2. Evidence of done for ordinary work.**
- **Evidence:** the user asked how a change had been tested or whether the agent was guessing,
  asked whether a change had reached their own config,
  and reported that a change claimed as done still did not work.
- **Research:** Tier A. 26% of failed runs fabricate success;
  verification failures are a whole MAST category.
- **Fix:** a global `AGENTS.md` line: the final reply says what was run to see the change working, and what was not verified.
  Optionally add a Stop hook.
- **Why not a skill:** its trigger would be every task completion, which is always-on.

**H3. Destructive or shared-environment operations.**
- **Evidence:**
  - wiping a cloud account;
  - copying production data;
  - configuring machines on a home network;
  - flashing firmware.
- **Fix:** permission `deny`/`ask` rules, or a skill-scoped hook for a session mode such as `/careful` (research-vendor.md §9).
  `delegate` already makes these wait when the work is delegated.

**H4. Skill trigger evals.**
- **Why:**
  - the rubric's C2 and C10;
  - lexical overlap between sibling descriptions misroutes skills (Dela Rosa; SkillRouter);
  - 24 skills share overlapping vocabulary: review, design, goldfish, vision, agent-readiness.
- **Constraint:** the user retired `create-benchmark` and `benchmarking-the-harness` on 2026-12-04, and rejected replay baselines.
- **Fix:** if anything, a deterministic repository script next to `scripts/check-skill-deps` that flags description overlap,
  or that runs a small trigger-prompt set.
  Not a skill.

**H5. Release setup and cutting releases.**
- Correctly lives per repository; one project already has its own release skill.
- Nothing global is needed.

## 5. Gaps considered and rejected

- **Planning and ticket breakdown (#3).**
  - **The evidence for it is strong:**
    - 45 prompts in opencode asking the agent to implement one ticket file, 2026-08-06 to 08-25, across three projects;
    - written by `to-tickets` and run by `batch-implement`;
    - Jira ticket creation at work.
  - **Why rejected:**
    - the user deliberately retired both skills (2026-09-21);
    - `design/DESIGN.md` records why: models choose their own steps from a spec, and a fixed plan takes that judgment away;
    - `orchestrate` and `agent-workspace` took over the role.
  - **Ask the user:** confirm this still holds, since it was the highest-volume workflow in Aug–Sep.
- **TDD (#5), security review (#11), frontend taste (#19), performance, accessibility and observability (#20).**
  - Craft guidance, which is a non-goal.
  - Security has a built-in, and the evidence is weak (5 messages).
- **Library and API reference, scaffolding, migrations, runbooks, data fetching (#15–18, V).**
  - Environment-specific, so they belong in project skills, where the user already keeps them.
  - A global version would impose one codebase's conventions on every other.
- **Router or using-skills (#25).** Excluded by the vision's "small skills over one that routes".
- **A requirements interview like grill-me (#1).**
  - Already the job of `design` and `vision`.
  - A question-heavy skill would contradict `design`'s "ask requirements once, never ask facts".
- **Triage of test-drive feedback (#22).**
  - Some evidence:
    - lists of feedback from trying an app, in three projects;
    - a prioritised list where the user picked what to do now and what to park.
  - But the shape is already in `find-friction` and `agent-readiness` (ranked findings, the user picks), and the Chief of Staff covers it in a workspace.
  - Watch for it; no skill yet.
- **Stacked PRs.** Tool-specific, with 3–4 mentions.
- **Repository release setup (`setup-repository`).** Used twice in September, then retired;
  the vision says "keeping old skills" is a non-goal.
- **Presentations, emails, CV, time tracking.**
  - Covered by `unslop` and `second-brain`, or by project skills for time tracking.
  - Most are not engineering work.

## 6. Questions for the user

1. **R1:** a global `integrate` skill, or one line in the global `AGENTS.md`?
2. **R2:** does retiring `pair-program` also rule out a `teach` mode where the user writes the code?
3. **R3:** does `design/DESIGN.md`'s "leaves out prototypes" rule out a separate `spike` skill, or only putting prototypes inside `design`?
4. **Rejected planning:** is the retirement of ticket breakdown still the intended direction, given how much it was used in August?
