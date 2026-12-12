# Skill evaluations

Audits of the skills in this repository,
each scored against a rubric built from research on skill design.
One folder per audit, named by its date.
Each audit is a snapshot:
its file:line references point at the skills as they were that day,
so read them against the commit from that date.

## 2026-12-07

The first audit.
It covers all 24 skills in `skills/`,
a routing test of their descriptions as one table,
and a gap analysis of the skills I might be missing.
Start with `2026-12-07/REPORT.md`;
the other files are the evidence behind it.

| File | What it holds |
|---|---|
| `REPORT.md` | The synthesis: scoreboard, findings that cut across skills, each skill's score and improvements, the gap analysis, and the decisions left open |
| `rubric.md` | The 11 criteria, their weights, the scoring bands, and the value tiers |
| `research-papers.md` | Academic work on skills and agent context files (SkillsBench, SWE-Skills-Bench, AGENTS.md studies, skill security) |
| `research-vendor.md` | What Anthropic, OpenAI, opencode and the agentskills.io spec say about skills, listing budgets, and harness behaviour |
| `research-practitioners.md` | Blog posts and public skill collections from people who build with skills |
| `eval-group1.md` | Scores for bug, review, design, delegate, vision |
| `eval-group2.md` | Scores for orchestrate, catch-me-up, reflect, handoff, deepen, find-friction |
| `eval-group3.md` | Scores for skill-design, unslop, goldfish, cleanup-worktrees, show-me |
| `eval-group4.md` | Scores for agent-readiness, groove, create-verification-skill, maintain-verification-skill |
| `eval-group5.md` | Scores for recall, setup-memory, session-insights, agent-workspace |
| `routing.md` | Every description routed against 66 requests: collisions, the listing budget, and 12 proposed rewrites |
| `routing-requests.md` | The 66 requests, reusable as a routing test set |
| `routing-rewrites.md` | The proposed descriptions in full, with their lengths |
| `gaps.md` | The gap analysis, from the research and from my own session history |

Corrections made after the evaluators wrote their files:

- `eval-group2.md` says `handoff` was missing from the skill listing.
  It was listed in the session that ran the audit,
  so `REPORT.md` drops that finding.
- That Claude Code does not read `.agents/skills`
  is inferred from the vendor docs and from how `npx skills` installs,
  not tested directly.
- Five agents scored separate groups,
  so scores compare well within a group
  and only roughly across groups.
- The gap analysis names no projects
  and quotes none of my messages:
  it describes them instead.

## 2026-12-08

A research follow-up to 2026-12-07,
not a new audit:
it scores nothing.
Twelve papers the first audit did not cover,
each read in full by its own agent,
on what skills do, how developers oversee agents,
multi-agent work, and memory.
Start with `2026-12-08/REPORT.md`:
three themes, changes per skill,
and which skills to create or not.

| File | What it holds |
|---|---|
| `REPORT.md` | The synthesis: the papers and their weight, themes, per-skill changes, and skills to create, not create, or build as scripts |
| `papers/<arxiv-id>.md` | One analysis per paper: findings, relation to the earlier research, per-skill changes, and limits |

Notes on the evidence:

- Some agents read the papers through a fetch tool that summarises,
  and none saw the figures;
  each analysis says what it read.
- Its item labels (R1–R7, H1–H4, finding N)
  point into the 2026-12-07 audit.

## 2026-12-10

A session review, not a text audit:
how each skill performed in the 496 Claude Code and opencode sessions
from 2026-11-10 to 2026-12-10,
scored against a rubric per skill by one reviewer agent per skill.
Start with `2026-12-10/REPORT.md`.

| File | What it holds |
|---|---|
| `REPORT.md` | Scope, scoreboard, findings across skills, harness and repository findings, and the decisions left open |
| `method.md` | How sessions were inventoried, assigned and reviewed, and the common rubric criteria |
| `lanes/<skill>.md` | Each lane's rubric, scoreboard, findings and per-session notes |
| `lanes/routing.md` | Every request since 2026-12-04 against the skill it should have loaded |

Notes on the evidence:

- Most current skills date from 2026-12-04,
  so many lanes judged sessions that ran a predecessor (`engineering`, `author-skill`, `reflect-on-engineering`),
  and say for each finding whether today's text still allows it.
- Project names are replaced by W1 and P1–P3, because this repository is public.

## 2026-12-12

The first run of the trigger cases in `evals/`,
not an audit:
agents ran each request in a container,
and a grader read which skills they loaded.
opencode and Claude Code, both on DeepSeek-V4.1-Flash,
with the null baseline.
One trial per case and arm.
A second run the same day compares opencode 2.5.1 with 1.19.6.
Start with `2026-12-12/REPORT.md`.

| File | What it holds |
|---|---|
| `REPORT.md` | Setup, findings, and what the run does not cover |
| `trigger-table.md` | Every case and arm, as `scripts/eval-report` prints it |
| `trigger-table-2.md` | The second run: opencode 2.5.1 and 1.19.6, and Claude Code, after the timeout and grading changes |

## Building on an audit

- When a change acts on a finding,
  name the finding in the commit message,
  such as "cleanup-worktrees: stop classifying empty branches as merged (evaluation 2026-12-07)",
  so the next audit can tell what was addressed.
- Settle a decision that `REPORT.md` leaves open
  in the affected skill's `DESIGN.md`, as `AGENTS.md` asks,
  not here.
- Run `routing-requests.md` again after changing descriptions:
  each request should load the skill in its brackets,
  and only that one.
- For the next audit,
  start a new dated folder,
  copy the rubric,
  and record any change to a criterion or weight there with the reason,
  so scores stay comparable or the difference is explained.
  Compare its scoreboard with this one.
