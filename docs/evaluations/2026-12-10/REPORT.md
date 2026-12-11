# Session review 2026-12-10: how the skills performed in real work

The first audit scored the skills' text (`../2026-12-07/`).
This one scores what agents did with them:
a rubric for each skill,
and one reviewer per skill reading the sessions where it loaded,
or where its predecessor did.
Each lane's rubric, scoreboard, findings and per-session notes are in `lanes/<skill>.md`.
How the review was run is in `method.md`.

## Scope

- **Question:** how well each skill performed in real sessions, and where the setup can improve.
- **Harnesses:** Claude Code and opencode, all projects, personal and work,
  top-level and child sessions.
  opencode rct / remote-cloud-testing sessions were left out without being opened.
- **Time range:** 2026-11-10 00:00 to 2026-12-10 24:00 CET.
- **Eligible:** 496 sessions (344 Claude Code, 152 opencode; 129 of them child sessions),
  all inventoried from metadata.
- **Reviewed in depth:** 165 session reviews across 11 skill lanes
  (some sessions sit in two lanes, such as an orchestrator that also ran design work),
  plus a routing pass over the 73 top-level sessions since 2026-12-04 that held real work
  (8 held only `/clear`).
- **Sampling:** every session that loaded a lane's skill or read its predecessor's playbooks was reviewed,
  except `author-skill`: its most recent 10 of 42 sessions were reviewed as a sample.
  Skills with no session got no lane; the routing pass checked whether they were needed.
- **Skipped:** `ses_dee5dc09…`, an earlier review of past sessions, skipped by the lanes it fell into
  and reviewed by the reflect lane as a reflect run. This review's own session.
- **Project names** are replaced in all files by W1 (the work project most opencode sessions came from)
  and P1–P3 (personal projects), because this repository is public.

## At a glance

Most of today's skills are six days old.
`engineering` was split into seven skills on 2026-12-04,
so in this window most evidence comes from its playbooks,
and **15 of 23 skills did not load in a single session**,
including `review`, `reflect`, `recall` and `handoff`;
of the 8 that did, `delegate` and `bug` ran only versions older than today's.
Where the current text did run
(`design`, `delegate`, `goldfish`, `orchestrate`, `vision`, `skill-design`),
every reviewed session reached its goal, some only after a correction,
and the outward-action gates held everywhere:
no push, merge or PR without the user's words.

The biggest finding is a broken route:
`unslop` loaded 27 times, all through `engineering`'s references,
and **not once since 2026-11-25**.
In that time agents wrote public READMEs and a pitch page without it.

The second is a pattern across four skills:
**the agent hands the user more to decide than they can take in.**
The user answered "its a bit much" and "use the simplest options for everything"
(`99b3069c`), and "just merge it" after a third goldfish round (`b2b73bfb`).

## Scoreboard

Verdicts are judgments from the lane files, not computed scores.
"Current runs" counts sessions that ran today's text, or a version close to it.

| Skill | Sessions reviewed | Current runs | Verdict | The one change that matters most |
|---|---:|---:|---|---|
| orchestrate | 9 | 6 | Works: briefs carry the user's words (64 of 65, up from 5 of 41 under the playbook) | State the pattern before spawning even when the user named it, or drop the rule (2 of 6 skipped it) |
| design | 14 | 6 | Works: asking about failure paths first changed 4 of 4 designs | Settle a spec's design gaps instead of sending option lists back; treat "build it" as acceptance |
| goldfish | 7 | 7 | Readers work; reports overwhelm | Lead with the user's decisions, batch the fixes the code settles, re-reads report only blockers and majors |
| vision | 4 | 4 | Works: every rule changed a decision at least once | On every revision, prune to one page and run the past-decisions check |
| delegate | 8 | 0 of the 12-08 rewrite | Gates held 7 of 7; opening lines and evidence split missing (rewrite since, untested) | Name "acting with my accounts on an outside service" as a wait; tighten the description |
| skill-design | 22 | 12 | Push-back gate and harness settings work; the evidence rule never changed a decision | Trigger on skill ideas, not only on changes; ask for one cheap trial before integrating |
| bug | 15 | 1 (first version) | Reproduce-first and diagnose-then-fix held in 4 of 4 fixes | Make "class of mistake" a required line in the reply (dropped in 2 of 3) |
| review | 38 | 0 | Predecessor only | Defects the change did not introduce are not blockers (3 of 11 reviews, 5 false blockers, ~7 extra runs) |
| deepen / find-friction | 16 | 0 | Predecessor only | Merge `deepen`'s two waits into one (3 of 3 asked once and nothing went wrong) |
| unslop | 27 | 27 | Docs clean, but so is the baseline; **route broken since 11-25** | Description leads with the moments: PR/MR body, ticket, README, ADR, pitch page, email |
| reflect | 4 | 0 | Predecessor only | Say where a change the user asks for in so many words goes (direction question, see below) |
| routing (all) | 73 prompts | – | 3 misses that cost something, 2 false loads | `unslop`, `delegate`, `design` descriptions (exact wording in `lanes/routing.md`) |

Never loaded in the window, with the routing verdict:
never needed: `recall`, `catch-me-up`, `review`, `agent-readiness`, and every user-invoked skill
(`capture-eval`, `cleanup-worktrees`, `create-verification-skill`, `maintain-verification-skill`,
`deepen`, `find-friction`, `make-into-a-skill`, `session-insights`, `show-me`).
Borderline once each: `handoff` (`6339518b`), `find-friction` (`d69f6d41`, where `/orchestrate` was chosen).
Missed once each: `bug` (`cf265f6c`, no harm), `vision` (`70904f3a`, after compaction).

## Findings across skills

### 1. The `unslop` route went with `engineering`

All 27 loads came through `engineering`'s PR-description and review-output references
or through briefs that passed them on.
Those were removed on 2026-12-04 (`6d3d95e`);
only `review` still points at `unslop`, and `review` has not loaded since.
Since then, 9 of 73 sessions wrote prose for outside readers without it,
4 clearly (`bc3632f1` pitch page, `c2f72b1d` and `4647b33b` public READMEs, `e07163ae` org-wide plugin README).
Whether `unslop` made the earlier docs better cannot be told:
docs in the same project written without it were as clean (`lanes/unslop.md`).

- **Change:** the `unslop` description leads with the moments (wording in `lanes/routing.md`, 266 → 333 chars).
  Decide whether chat replies count.
- **Change:** replace the "Self-audit" step with a mechanical search for dashes, curly quotes, emoji and the listed words;
  the only slips that got through were of that kind (`ses_e109c38f…`, `ses_e15466fd…`).
- **Lesson for the next split:** when retiring a skill, list which other skills it routed to.

### 2. Too much comes back to the user at once

| Where | What came back | Evidence |
|---|---|---|
| goldfish | reports of 14+ findings with options each | 3 of 4 sessions; user gave up on the volume in 2 |
| design | about a dozen spec gaps as option lists | `99b3069c` |
| deepen (predecessor) | two separate waits where one question served | 3 of 3 |
| review (predecessor) | pre-existing defects raised as blockers | 3 of 11 reviews |

`99b3069c` shows up in both the goldfish and the design lane; it is one event, counted once.
The common change: **bring the user decisions, each with a recommendation; settle what the code or the skill already settles; batch the rest for one approval.**
The per-skill wording is in each lane file.
This fits `design`'s own rule that design decisions are the agent's;
the agents did not apply it under review pressure.

### 3. Rules that only live in the instructions get skipped; rules with a slot in the reply hold

Steps that are part of a fixed reply shape held
(delegate's decisions list: 7 of 7; design's failure-path question: 4 of 4).
Steps that are free-standing instructions were dropped without a word:

- bug: the class-of-mistake check, 2 of 3 fixes;
- orchestrate: stating the pattern before spawning, 2 of 6 (2 more partial);
- delegate: the goal / not-touched / done-check opening, 0 of 7 complete;
- vision: the past-decisions check on a revision, 1 of 2;
- skill-design: the with/without test, 0 of 22.

None of these skips led to a user correction except vision's, where it fed the growth problem.
For each one, decide: give it a required slot in the reply, or remove it
(`skill-design`: "a rule that never changes a decision is a candidate for removal").
My recommendation per rule: slot for bug and delegate (they protect the user's review),
remove or soften orchestrate's announcement (no user ever redirected a pattern), and
for skill-design see finding 5.

### 4. The newest text is untested

The 12-08 rewrites (`delegate` opening and evidence split, `orchestrate`'s "read reports as claims",
`review`'s re-review rule, `bug`'s "go on to the fix") have not run in any session.
Several of this review's findings are marked "addressed since, unverified" for that reason.
The next session review should target exactly these.

### 5. Skills change faster than evidence arrives

`agent-workspace` was reshaped in 5 sessions over 6 days, then retired;
`setup-memory` was retired a day after it was created (`lanes/skill-design.md`).
No session tested a skill with and without it.
The agents said so plainly, but it never changed a decision.
Options (your call): ask for one cheap trial before integrating
(a subagent plans one real request with the skill, one without);
or keep only the honest statement of what was tested.
Building the with/without script from the 12-08 research would make the first option cheap.

### 6. Harness and repository

- **Co-author lines.** 31 of the 51 commits in this repository since 12-04 carry `Co-Authored-By`,
  against your global CLAUDE.md.
  The cause is the harness: Claude Code injects an attribution instruction into every session
  (it did in this one), and the CLAUDE.md rule loses often.
  No attribution setting is configured.
  The fix belongs in Claude Code settings (`attribution` for commits and PRs set to empty), not in a skill.
- **Concurrent sessions.** `4f412b08` integrated another session's commit (`1e356b46`'s) before you approved it there.
  A check in `AGENTS.md`'s integrate steps would help: integrate only commits this session made
  or that you named.
- **`skills/show-my-prs/`** is an empty, untracked directory left on disk; delete it.
- **`skill-contracts.toml`** holds no contracts since `groove` was retired; the check still runs dependencies.
  `AGENTS.md` and `CONTEXT.md` still describe the contracts as if some existed:
  either add the ones you still want (such as keeping the way-of-working skills independent of each other)
  or say there are none for now.
- All 23 installed copies match the repository.
  `scripts/check-skill-deps` passes.
  The descriptions total about 10.4k characters.

## How you prompt

- Blanket answers like "use the simplest options for everything" and "just merge it"
  are what you say once the volume is too much.
  Saying up front how many decisions you want to see per round would stop that before it starts.
- Handing a task over with "come back with a report" or "build a POC" loaded `delegate`
  although you stayed (`4f00dcc1`, `b2524322`).
  If you want delegate behaviour there, say you are away. Otherwise the description fix covers it.

## Addressed since

- Re-reviews reading the whole branch (3 of 3 in the predecessor): the 12-08 re-review rule covers it,
  but a fresh subagent lacks the previous review; `lanes/review.md` proposes one clause for that.
- Parallel lanes without a written interface (`d69f6d41`): today's interface-file rule covers it.
- Edits beyond the approved proposals in reflection runs (2 of 4): today's `reflect` forbids it.
- Surveys by reading that overstated findings (2 of 2): `find-friction`'s probe rule addresses it;
  no run yet shows it working.

## Decisions waiting for you

1. `unslop`: should chat replies count as outward prose?
2. Rules that never changed a decision (finding 3):
   slot or remove, per rule. My recommendation is above.
3. `skill-design`: a required cheap trial before integrating, or only a statement of what was tested (finding 5).
4. `reflect`: does a change you ask for in so many words go where you say,
   regardless of the one-session rule? (`lanes/reflect.md` F1; record the answer in its DESIGN.md.)
5. `review`: bring back the MR/PR-opening guidance that went with `engineering`?
   14 predecessor sessions used it; check sessions after the retirement first.
6. A request to make code follow an architecture you describe has no clear skill (`lanes/deepen-find-friction.md` finding 3).
7. Claude Code attribution setting (finding 6).

## Decisions taken, 2026-12-11

1. `unslop`: chat replies count. The description now leads with the moments, chat replies first.
2. Rules that never changed a decision are removed:
   `bug`'s class-of-mistake step, `orchestrate`'s announcement, and `delegate`'s goal / not-touched / done-check opening.
   `vision`'s past-decisions check stays: its skip led to a correction, so it is not one of them.
3. `skill-design`: no run is required before integrating; what was tested is stated plainly.
4. `reflect`: a change the user asks for in so many words goes where they ask.
5. `review` does not get PR/MR-opening guidance back: it depends on the project, so it belongs in each project's `AGENTS.md` or docs. Recorded in `skills/review/DESIGN.md`.
6. No skill for making code follow a described architecture.
7. Done by the user in Claude Code settings.
