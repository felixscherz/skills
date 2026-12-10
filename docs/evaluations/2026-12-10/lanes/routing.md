# routing: session review 2026-12-10

## Scope and coverage

- **Assigned:** the 81 top-level sessions since 2026-12-04 in `data/routing.json`
  (78 Claude Code, 3 opencode), without this review's own session.
- **Reviewed:** 73.
  For each one I read the user prompts, the first agent turns after them, and every skill load.
  Where routing was unclear, I read the session in detail
  (`4f00dcc1`, `b2524322`, `70904f3a`, `c2f749eb`, `0b2e8561`, `bc3632f1`, `c2f72b1d`, `e07163ae`, `d69f6d41`, `fca227ae`).
- **Skipped, 8 empty:** sessions that hold only `/clear`
  (`79b7688f`, `3996fcd0`, `5f752535`, `d899b67a`, `39eb35e3`, `8b31334a`, `c15b8ee1`, `e709190e`).
- **Limits:**
  - For opencode, the viewer prints only the user prompts.
    Its skill loads come from `routing.json`, which records none for the 3 opencode sessions.
  - `ses_da9861ca` (a work project) mentions the excluded project.
    I read its prompts only, to route it, and nothing more.
  - Child sessions are out of scope (the orchestrate lane checked them).
  - When a description changed during the window, I judged each session against the description it had then.
    The ones that matter here:
    - `skill-design` became model-invocable at `9c03044` (2026-12-04 22:21 CET).
    - `author-skill` and `engineering` were retired on 12-04.
    - `agent-memory` became `recall` on 12-07 (17:22 CET).
    - `groove` was retired on 12-08.

    The descriptions of `bug`, `design`, `delegate`, `vision` and `unslop` did not change after any session that counts against them
    (`bug` last changed at `cc0ef34`, before every `bug` request but one).
    So every miss below holds under today's text.
- Timestamps in the transcripts are UTC, and commit times are CET.
  I compared them in the same zone.

## Rubric

For every user request that starts a new piece of work:

| | Question | Source |
|---|---|---|
| a | Which current skill(s) should load, by the description that day | `git show <sha>:skills/<name>/SKILL.md` |
| b | Which loaded, and how: auto, a slash command typed by the user, or an instruction-file pointer | Skill tool calls; `<command-name>` |
| c | Verdict | see below |
| d | Likely cause of a miss or false load | description wording; user-invoked skill (`disable-model-invocation`); harness; agent noncompliance; an AGENTS.md / CLAUDE.md pointer; compaction |

Verdicts:
- **hit:** the right skill loaded before the work it governs.
- **late:** it loaded, but only after the agent had already advised or decided.
- **miss:** a skill's description covers the request, and the skill did not load.
- **soft miss:** the description covers it on a literal reading, but the request was trivial or the skill's idea arguably does not fit.
- **false load:** a skill loaded that the request did not call for.
- **NSA:** no skill applies.
- **UI:** the request falls in a user-invoked skill's territory, so the model could not load it.
- **era:** a hit on a skill that has since been retired.

## Requests

D = date (December). Load: `/x` = the user typed the slash command; "ptr" = loaded because an instruction file says to.

| Session | D | Request (kind only) | Expected | Loaded | Verdict | Cause |
|---|---|---|---|---|---|---|
| 438a161f | 04 | how to get started with an agent-sandbox tool | – | – | NSA | |
| 73079880 | 04 | errors from a tool's server, make it work | bug | bug | hit | |
| aac9dfb3 | 04 | uninstall a global skill | – | – | NSA | |
| c2f749eb | 04 | "do we need a skill for X?", using the notes | skill-design (user-invoked then), second-brain | – | UI / miss (second-brain) | read the vault through the Backrooms MCP with no skill |
| aa2ac40a | 04 | new skill idea, then extend an existing skill | author-skill | author-skill (at the edit) | era | |
| b70b0550 | 04 | make skills durable, split `engineering` | author-skill | author-skill | era | |
| b5a70809 | 04 | build a skill from named notes | author-skill (+second-brain) | author-skill | era; second-brain not loaded | read the named notes with `cat` |
| 32951235 | 04 | retire named skills (decision already made) | – | – | NSA | |
| ac264f6e | 04 | compare skills with others', create two skills | author-skill | author-skill | era | |
| 7c4c6f46 | 04 | new vision skill | author-skill | author-skill | era | |
| 59ea522b | 04 | vision for the repo; DESIGN.md per skill; fix skill drift | vision, skill-design | `/vision`, skill-design (ptr: global CLAUDE.md) | hit | |
| 92d8b012 | 04 | reshape a skill to a pasted convention | skill-design | skill-design | hit | |
| 0b2e8561 | 04 | change a skill's guidance ("reflect on the design skill") | skill-design | – | **miss** | read `durability.md` with `cat` instead; the right part was reached anyway |
| 29e47f0a | 04 | skill ideas from the notes; new goldfish skill | second-brain; author-skill | both | hit / era | |
| 8d4f2970 | 04 | next steps; features; a Ctrl+C bug | agent-memory; engineering | both | era | |
| 51326349 | 04 | roadmap; build items | agent-memory; delegate | agent-memory, `/delegate` | era / hit | |
| 382f34e2 | 04–05 | what is left; "it's delegated to you" | agent-memory; delegate | both | era / hit | |
| 9f9e8b1e, 8ae8ec54, d57c9dca, bdda123a | 04 | think or write in the notes vault | second-brain | second-brain | hit (4) | ptr: vault AGENTS.md says to always load it |
| 2e91c995 | 04 | dream on notes | second-brain | `/second-brain` | hit | |
| 0b5f0421 | 05 | new orchestrate skill | skill-design | skill-design | hit | |
| 34f7b02e | 05 | check vision and architecture | goldfish | `/goldfish` | hit | |
| aa4837ca | 05 | design a system; vision | design, vision | `/design`, `/vision` | hit; vault read without second-brain | |
| 4f00dcc1 | 05 | build a throwaway POC from draft specs, "don't worry about refined" | – (design excludes prototypes) | delegate | **false load** | read "build it" as a hand-over; the user stayed, answering 30 min later |
| 4f00dcc1 | 05 | fold the POC's lessons into the spec and vision | design, vision | design, vision | hit | |
| 70904f3a | 05 | "I delegate this to you, orchestrate": rebuild from specs | delegate, orchestrate (+design: building from a spec) | delegate, orchestrate, groove (ptr) | hit; design's build-from-spec clause did not fire | |
| 70904f3a | 06 | update the vision with what the devlog found | vision | – | **miss** | late in a compacted, 54-prompt session |
| e79ab71e | 05 | home-infra migration | agent-memory | agent-memory | era | |
| 99b3069c | 06 | check spec; narrow the scope; implement | goldfish, design, orchestrate | `/goldfish`, design, `/orchestrate` | hit | |
| 8c3f2198 | 06 | "my VPN is broken, can you check" | – (not a code defect) | – | NSA | |
| fdef368f | 06 | check docs; design session | goldfish, design | `/goldfish`, design | hit | |
| ses_db5011c7 | 06 | set up a travel router, troubleshoot (opencode) | – | – | NSA | |
| babaec36 | 07 | an installer error caused by the environment, fix it | bug | – | soft miss | fixed in 2 minutes |
| ed6be57e, 61c89da2, c5605297 | 07 | integrate or merge a branch | – | – | NSA (3) | |
| 1e356b46 | 07 | improve skill-design from research | skill-design | skill-design | hit | |
| 4f412b08 | 07 | new capture-eval skill | skill-design | skill-design | hit | |
| ed93eda6 | 07 | research papers with a subagent each, propose skill changes | orchestrate (+skill-design) | orchestrate | hit; skill-design not loaded | proposals only, no skill edited |
| b2524322 | 07 | research, build a rubric, grade every skill, "come back with a report" | orchestrate, skill-design | `/orchestrate`, delegate | **false load** (delegate); skill-design not loaded | the agent loaded delegate on its own; it read skill-design with `cat` |
| ac3f1b2d | 07 | reshape a memory skill into two | skill-design | skill-design (2nd turn) | late | ptr: CLAUDE.md fires on "change" |
| f7a26353 | 07 | "I delegate to you": build toward the vision | delegate | delegate, groove (ptr) | hit | |
| 1e3a7730 | 07 | compare with an alternative; change the vision | vision | vision | hit | |
| 33525fc9 | 07 | "I delegate this to you": make the product usable | delegate | delegate, groove (ptr) | hit | |
| 33525fc9 | 07 | console error in the UI the agent had just built | bug | – | soft miss | regression in the session's own work |
| b2b73bfb | 07 | check architecture and vision; settle open decisions into the vision | goldfish (+vision) | `/goldfish` | hit; vision soft miss | the vision edits were done under goldfish |
| d69f6d41 | 07 | find what to polish in a codebase, then fix tier 1 | orchestrate; find-friction territory | `/orchestrate` | hit / UI | the user chose `/orchestrate`; specialist reviewers produced the ranked list |
| e07163ae | 07 | is a plugin API ready? build a plugin, write its README | – / design (borderline); unslop | – | **miss** (unslop); design borderline | README for an org-wide plugin |
| 6339518b | 07 | home: set up an agent server; "summarize this investigation" | handoff (borderline) | – | soft miss | the summary was pasted into `1e3a7730` a minute later; the user never said it was for an agent |
| e2edb22f | 08 | apply a report to the skills; create a new skill | skill-design | skill-design | hit | |
| b661645b | 08 | new user-invoked assess-skill | skill-design | skill-design | hit | make-into-a-skill's "write a skill for X" also claims this (user-invoked) |
| 3d2308de | 08 | retire 3 skills; reflect vs session-insights | skill-design | skill-design (at the retire step) | late | ptr |
| bc3632f1 | 08 | single-page pitch for the product | unslop | – | **miss** | published as an artifact |
| a85c9d51 | 08 | dream on notes with subagents | second-brain, orchestrate | `/second-brain`, orchestrate | hit | |
| 2b285a86 | 08 | develop positions in notes | second-brain | second-brain | hit | |
| dbfcef04 | 08 | work plugin: config, port code, update README | – (unslop soft) | – | NSA / soft miss | |
| 6c85733e | 08 | OS crash log | – | – | NSA | |
| ses_da9861ca | 08 | fill in a timesheet (opencode) | – | – | NSA | |
| c2f72b1d | 09 | new CLI tool as its own Go product; README; a build error | design, unslop | – | **miss** (design, unslop) | built after one turn; the agent asked the naming and behaviour questions after writing the code |
| 2ffbe03f | 09 | new skill idea, then an option in reflect | skill-design | skill-design (3rd turn) | late | ptr |
| 110d652e | 09 | integrate | – | – | NSA | |
| f1e6a408 | 09 | getting started; small config key; remove a mention | – | – | NSA | |
| 6edfc452 | 09 | a UI library question, then a build-step decision | design | design (2nd turn, at the decision) | hit | |
| 557d26e8 | 09 | setup feedback, then a redesign; README walkthrough | design (+unslop soft) | design | hit | |
| ccb62163 | 09 | is the product ready for my team? | – | – | NSA | |
| 2284361e, 2dd46f2d | 09 | vault config; notes on memory | second-brain | second-brain | hit (2) | |
| cf265f6c | 09 | "CI failed on GitHub, not sure why" | bug | – | **miss** | no harm: cause found and fixed |
| 4647b33b | 09 | config question, then a README change pushed to a public repo | unslop | – | **miss** | |
| b3bf8782 | 09 | scrub names, rewrite history | – | – | NSA | |
| dd525849 | 10 | add a browser-routing rule | – | – | NSA | |
| 74ea0cf6 | 10 | questions on sandbox tools and git | – | – | NSA | |
| fca227ae | 10 | remote-access question | – | – | NSA | the repo's own `memory/` and docs answered it, so recall was not needed |
| ses_d9fd3e06 | 10 | "something is strange": odd IDs; a slow page (opencode) | bug | – | soft miss | turned out to be missing data |

## Per-skill counts

Requests since 2026-12-04, top level only.
`/` = loads the user typed.

| Skill | Mode | Loads | Hits | Late | Misses | Soft | False loads | Read |
|---|---|---|---|---|---|---|---|---|
| skill-design (after 12-04 21:21Z) | model | 10 | 7 | 3 | 1 (`0b2e8561`) | 2 not loaded, read with `cat` (`b2524322`, `ed93eda6`) | 0 | works; loads at the edit step (see the skill-design lane) |
| second-brain | model | 10 (2 `/`) | 10 | 0 | 1 (`c2f749eb`) | 2 (`aa4837ca`, `b5a70809`) | 0 | fits its description every time |
| delegate | model | 7 (1 `/`) | 5 | 0 | 0 | 0 | **2** (`4f00dcc1`, `b2524322`) | wording |
| orchestrate | model | 6 (3 `/`) | 6 | 0 | 0 | 0 | 0 | clean |
| design | model | 6 (1 `/`) | 6 | 0 | 1 (`c2f72b1d`) | 1 borderline (`e07163ae`); build-from-spec clause 0 of 2 (`70904f3a`, `f7a26353`) | 0 | needed, missed once |
| vision | model | 4 (2 `/`) | 4 | 0 | 1 (`70904f3a`) | 1 (`b2b73bfb`) | 0 | |
| goldfish | model | 4 (4 `/`) | 4 | 0 | 0 | 0 | 0 | never loaded on its own; never needed beyond the slash uses |
| bug | model | 1 | 1 | 0 | 1 (`cf265f6c`) | 3 (`babaec36`, `33525fc9`, `ses_d9fd`) | 0 | barely needed |
| unslop | model | **0** | 0 | 0 | **4** (`bc3632f1`, `c2f72b1d`, `4647b33b`, `e07163ae`) | 5 (READMEs in `4f00dcc1`, `70904f3a`, `557d26e8`, `dbfcef04`; `docs/evaluations` README in `b2524322`) | 0 | **needed and missed** |
| recall (from 12-07 16:22Z) | model | 0 | – | – | 0 | 0 | 0 | never needed: repo docs and memory folders answered (`fca227ae`) |
| handoff | model | 0 | – | – | 0 | 1 (`6339518b`) | 0 | barely needed |
| catch-me-up | model | 0 | – | – | 0 | 0 | 0 | never needed: no "where are we" or return-after-absence request |
| review | model | 0 | – | – | 0 | 0 | 0 | never needed at top level; reviewers ran as subagents |
| agent-readiness | model | 0 | – | – | 0 | 0 | 0 | never needed |
| reflect, session-insights, make-into-a-skill, capture-eval, cleanup-worktrees, create-/maintain-verification-skill, deepen, find-friction, show-me | user | 0 | – | – | – | UI territory 1 (`d69f6d41`, find-friction) | – | never invoked; only find-friction's territory came up, and the user reached for `/orchestrate` |
| groove (retired 12-08) | model | 3 | 3 (ptr: P1 AGENTS.md) | | | | | pointer removed 12-09 (`f1e6a408`) |

Outside the vault, second-brain loaded in `29e47f0a`: a question about the notes from the skills repo, which fits.
The Backrooms MCP server carries the vault's AGENTS.md in its instructions.
That probably explains why vault reads outside the notes repo skipped the skill.
All 3 such sessions only read, and nothing went wrong.

Slash share: the user typed 13 of the 48 loads of current model-invocable skills (second-brain included), and every goldfish load.

## Findings

Ranked by frequency and cost.

### 1. unslop never loaded, and outward prose was written in 9 sessions without it

- **What happened:** unslop has 0 loads since 2026-11-25, and 0 in the 73 sessions here.
  No PR or MR was opened at top level after 12-04: no `gh pr create`, `glab mr create` or `gh issue create`.
  But outward prose was written:
  - 4 clear cases:
    - a published pitch page (`bc3632f1`);
    - READMEs for a public repo (`c2f72b1d`, `4647b33b`; the second was pushed for a PR);
    - a README for an org-wide plugin (`e07163ae`).
  - 5 softer cases, READMEs in personal repos and one in this public repo
    (`4f00dcc1`, `70904f3a`, `557d26e8`, `dbfcef04`, `b2524322`).
  - Commit messages were written in most sessions.
    The description does not list them, and I don't count them.
- **Sessions:** 4 clear and 5 soft, of 73.
- **Cause:** description wording, now that the second route has gone.
  Its first clause, "whenever another skill references unslop", now covers `review` only,
  and review never loaded at top level.
  The rest of the description opens with what the skill does ("Cut AI tells"), not with the moments that call for it.
  "Docs" is too vague to fire on "write a README" or "a pitch page".
- **Status:** observed under current guidance (the description has been unchanged since 11-27).
- **Proposed change:** in the `skills/unslop/SKILL.md` description, lead with the moments.
  This agrees with the unslop lane's proposal and adds READMEs and pitch pages from this evidence.
  266 → 333 chars:
  > Use when writing or revising text that people outside the session will read: a README or other docs, a PR or merge request description or comment, an issue or ticket, release notes, a pitch or landing page, an email, or a blog post. Cuts AI tells from that prose. Not for text meant for agents (SKILL.md, AGENTS.md, handoff prompts).

### 2. delegate loads when the user asks for a result, not when they hand over decisions

- **What happened:** in 2 of 7 delegate loads, the user did not hand the task over:
  - `4f00dcc1`: "I want a POC built ... don't worry about making this initial POC super refined".
    The user stayed, and was back with feedback 31 minutes later.
  - `b2524322`: "/orchestrate ... come back with a report ... Use subagents".

  In both, the agent loaded delegate on its own and announced "treating this as delegated".
  The user did not object, and nothing irreversible followed.
  But the agent made the calls that would otherwise have waited:
  in `4f00dcc1`, every design call on a Draft spec.
  The 5 hits all carry the user's own words: "I delegate this to you" or "/delegate", plus "it's delegated to you" (`382f34e2`).
- **Sessions:** 2 of 7 loads (`4f00dcc1`, `b2524322`).
- **Cause:** description wording.
  "Hands a task over" fits any request for a finished piece of work.
  The user's own phrases ("come back with a product", "come back with an updated version") sit next to "I delegate" in the hits,
  so an agent can learn the wrong cue.
  The skill's DESIGN.md says a delegation "read too widely can cost something I cannot undo".
- **Status:** still possible under current guidance.
- **Proposed change:** in the `skills/delegate/SKILL.md` description, require the user's words, and name the false cue.
  342 → 453 chars:
  > Use when the user hands a task over and says they will not be there to answer, with words such as "I delegate this to you", "handle this on your own", "I won't be around, just do it", or "don't wait for me". Not when the user only asks for a result to come back to ("build a POC", "come back with a report"). Says which decisions the agent may then take in the user's place, which still wait, and how the reply reports them so the user can reverse them.

### 3. A new tool with an open shape was built without design

- **What happened:**
  - In `c2f72b1d`, the user proposed a new CLI and, in the second prompt, asked for it as "a Go based product" in another repo.
    The agent built it right away.
    It asked about naming, modes and installation only after writing the code (the user renamed the command at that point).
    design's DESIGN.md: "An agent does not build a design I have not agreed to."
  - In `e07163ae` (borderline), the user chose one of three options the agent had laid out, and the agent built the plugin straight away.
  - Every hit came from a prompt that itself asked a how-to-build question:
    "decompose this system" (`aa4837ca`), "think about the sandbox server first" (`99b3069c`),
    "I'm happy to go with a build step" (`6edfc452`), setup feedback (`557d26e8`).
  - design's "building from a spec" clause did not fire in either delegated implementation run from specs (`70904f3a`, `f7a26353`).
    delegate governs the waits there, so I propose no change for it.
- **Sessions:** 1 clear and 1 borderline, of 8 requests that left a design choice open.
- **Cause:** description wording.
  "Wants to work out how to build something" fires on a question about how to build, not on a request to build something new.
- **Status:** observed under current guidance.
- **Proposed change:** in the `skills/design/SKILL.md` description, add the request shape.
  404 → 464 chars:
  > Use when the user wants to work out how to build something before it is built, or asks for a new tool, service, or feature whose shape is still open - where functionality lives, how components or services interact, how something can be tested, or a change that does not fit the current model - and when writing, reading, changing, or building from a spec that records an agreed design. Not for prototypes or changes that follow a pattern the codebase already uses.

### 4. skill-design loads at the edit, not at the question

- **What happened:** the agent advised before loading skill-design
  in 3 sessions (`ac3f1b2d`, `3d2308de`, `2ffbe03f`),
  and did not load it at all for a request to change a skill (`0b2e8561`).
  In 2 more it read the skill's files with `cat` instead of loading it (`b2524322`, `0b2e8561`).
  The loads that did happen often cite the global CLAUDE.md line ("Load the `skill-design` skill first" before changing a skill),
  which fires on changing, not on discussing.
- **Sessions:** 4 of 13 skill-design requests (late or missed); 2 more reached it with `cat`.
- **Cause:** description wording plus the instruction-file pointer.
  The skill-design lane found the same thing.
- **Status:** observed under current guidance (`2ffbe03f` on 12-09).
- **Proposed change:** none of my own.
  I support the skill-design lane's finding 1: lead the description with the user's questions,
  and change the CLAUDE.md line to "Before discussing or changing a skill".
  `0b2e8561` adds a case: the user wrote "reflect on the design skill", which also brushes against `reflect`'s trigger word.

### 5. Vision edits made in the middle of other work do not load vision

- **What happened:**
  - "Update the vision with what we found" came late in a 54-prompt session that had been compacted (`70904f3a`), and vision did not load.
  - In `b2b73bfb`, the vision decisions were written under `/goldfish`.
- **Sessions:** 1 miss and 1 soft, of 6 vision requests.
- **Cause:** agent noncompliance after compaction.
  The description, "define, write down, or change a project's vision", matches the request literally.
- **Status:** still possible.
- **Proposed change:** none.
  The description is right, and a rule against compaction loss belongs to the harness.

### 6. bug was barely needed, and missed once without harm

- **What happened:** 1 hit (`73079880`) and 1 miss.
  The miss was "CI failed on GitHub, not sure why" (`cf265f6c`):
  the agent found the cause (a stale tag that still pointed at an old workflow) and fixed it, so nothing was lost.
  The soft cases are an environment install error (`babaec36`), a console error in UI the agent had just built (`33525fc9`),
  and "something is strange" in a work app that turned out to be data (`ses_d9fd`).
- **Sessions:** 1 clear miss of 2 clear bug requests.
- **Cause:** description wording.
  "A failing test" does not obviously cover a failed CI run.
- **Status:** observed.
- **Proposed change:** optional, low priority.
  Change "a failing test" to "a failing test or CI run" (390 → 400 chars).
- **CVE and vulnerability upgrades (question 4):** none in this window.
  The only case in 30 days is `ses_e1c0a7a20` (before 12-04, under `engineering`, see the bug lane).
  There the fix-a-bug discipline helped: the agent proved the vulnerable version before and after.
  - Recommendation: no new skill and no route for now (one request in 30 days).
  - If it recurs, add "a vulnerability or scan report to fix" to `bug`'s list (about +40 chars).
    That fits `bug`'s idea of proving a cause before claiming a fix.

### 7. Never needed versus needed but missed

- **Never needed in this window:**
  - `recall`: no request about earlier sessions after it was created on 12-07 16:22Z.
    Repos with their own `memory/` folder and docs answered the context questions (`fca227ae`).
  - `catch-me-up`: no return-after-absence request. After usage-limit pauses the user said "continue" (`70904f3a`).
  - `review`: no top-level review request. Reviews ran as orchestrated subagents.
  - `agent-readiness`.
  - All the user-invoked skills: `reflect`, `session-insights` (only this review), `make-into-a-skill`, `capture-eval`,
    `cleanup-worktrees`, `create-/maintain-verification-skill`, `deepen`, `show-me`.
- **Borderline:**
  - `handoff`, once: `6339518b` "summarize this investigation".
    The summary was pasted into another agent session a minute later, but the request never said it was for an agent.
  - `find-friction`, once: `d69f6d41` asked to "find opportunities to polish the codebase".
    That is find-friction's job ("find what to improve"), but the user typed `/orchestrate`, and the result fit.
- **Needed but missed:** `unslop` (finding 1), `design` (finding 3), `vision` (finding 5), `bug` (finding 6).
  None of the other low-use skills shows a miss.
- **No change proposed for the never-needed group.**
  Six days of data cannot say whether a skill earns its place.
  A user-invoked skill with no invocations costs nothing in Claude Code's listing.

### 8. Instruction-file pointers do much of the routing

- Three pointers did routing in this window:
  - The vault's AGENTS.md ("Always Load `second-brain`") explains all 7 automatic second-brain loads in the notes repo.
  - P1's AGENTS.md routed `groove` in 3 sessions until the user removed the mention on 12-09 (`f1e6a408`).
  - The global CLAUDE.md routes `skill-design`, late (finding 4).
- The user typed 13 of 48 loads (27%), including all 4 goldfish loads.
  So goldfish's automatic trigger has no evidence either way.
- **No change proposed.**

## What works

- **orchestrate:** 6 loads, all in sessions that spread work across agents. No false loads.
- **second-brain:** 10 loads, all fitting its description: working in the vault, or a question about the notes.
- **The 5 explicit delegations all loaded delegate,** and the agent announced it in its first message, as its DESIGN.md asks.
- **design loaded at the moment a decision was due** in `6edfc452` (second turn, when the build step came up) and in `99b3069c` (when the user narrowed the scope).
- **design stayed out of the POC** (`4f00dcc1`), as "Not for prototypes" intends.
- **No false load of a model-invocable skill other than delegate.**
  Simple integrate, merge, config and question requests (18 NSA requests) loaded nothing.

## Session notes

The request table above is the per-session record.
The sessions read in detail add only what the findings already cite.
