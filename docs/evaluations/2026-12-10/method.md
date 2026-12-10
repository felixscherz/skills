# How the 2026-12-10 session review was run

Following the `session-insights` skill,
with one reviewer agent per skill (the parallel-lanes pattern from `orchestrate`).

1. **Scope** agreed with the user first:
   both harnesses, all projects, 2026-11-10 to 2026-12-10 CET,
   opencode rct / remote-cloud-testing left out,
   only skills with sessions get a lane,
   full depth on every assigned session.
2. **Inventory from metadata.**
   A script listed every session in range with the skills it loaded
   (Claude Code `Skill` calls and slash commands; opencode `skill` tool calls)
   and the predecessor playbooks it read (`engineering`, `author-skill`, `reflect-on-engineering`),
   without printing content.
   Sessions were assigned to lanes by the current skill or by the predecessor playbook that maps to it.
3. **A compact viewer** gave the reviewers user prompts, agent text, skill loads,
   one line per tool call and tool errors,
   instead of raw transcripts.
4. **Each lane** wrote its rubric before reading sessions:
   six common criteria
   (R1 routing, R2 reached the right part, R3 gates, R4 outcome,
   R5 corrections attributable to the skill, R6 cost and friction)
   and four to eight criteria taken from the skill's own rules,
   each with what pass, partial and fail look like in a transcript.
   Each session was judged against the version it loaded, using git history.
5. **A routing lane** read the user prompts of every top-level session since 2026-12-04
   and recorded the skill each request should have loaded against what did.
6. **Checks by the coordinator:**
   every assigned session ID appears in its lane file;
   each lane's top finding was spot-checked against the transcript;
   lane files were scanned for URLs, credentials and company names,
   and project names replaced by W1 and P1–P3.

To repeat it, copy the common criteria and the lane layout from any lane file,
and compare the scoreboard in `REPORT.md`.
The 2026-12-07 rubric scores the skills' text and is not comparable with this one.
