# vision: session review 2026-12-10

## Scope and coverage

- Assigned: 4 Claude Code sessions, 2026-12-04 to 2026-12-07.
  One was in the skills repo and three in `P1`.
- Reviewed in full: 4.
  Partial: 0.
  Skipped: 0.
- No child sessions.
  The three `P1` sessions are one project's vision over four days:
  first draft (`aa4837ca`), revision after a proof of concept (`4f00dcc1`), and a widened purpose (`1e3a7730`).
  I count them as three uses of the skill on one vision, not three independent projects.
- Version: `vision` has one commit, `2b1a402` (2026-12-04 21:36).
  All four sessions show the loaded text in a "Base directory for this skill" message, and it matches `2b1a402`.
  The skill has had no changes since, so every finding is under current guidance.
  There is no `DESIGN.md`.
- Outside the sessions, I read the commits they produced, read-only:
  `4ed4c34` in the skills repo, and `82881bf`, `7df9f1c`, `c8cc07b`, and `8e86961` in `P1`.
  I also took word counts of `P1/docs/vision.md` from its history.

## Rubric

Common criteria R1 to R6, as in the brief.

The vision-specific criteria all come from `skills/vision/SKILL.md` at `2b1a402`, which is also today's text.

| ID | Rule (section: quote) | Pass / partial / fail / n.a. |
|---|---|---|
| V1 Draft from evidence, cited, inferences marked | Who decides: "draft from evidence … Cite where each statement came from, and mark every inferred statement as a proposal." | Pass: the agent reads README, history, notes, or specs first; the draft cites sources; inferred lines are labelled as proposals. Partial: evidence is gathered but not cited or not marked. Fail: the agent writes the vision from the request alone. n.a.: a revision whose content comes only from the user's answers. |
| V2 Draw it out of the owner | Who decides: "ask me what only I can answer, a few questions at a time, each with the options … and the one you would pick. Always ask about non-goals." | Pass: a few questions, each with options and a pick, and non-goals asked about explicitly. Partial: questions without options or picks, or no question about non-goals. Fail: no questions, so the vision is the agent's own. |
| V3 Wait for confirmation | Who decides: "Nothing goes in as decided until I have confirmed it." | Pass: the draft stays in chat or uncommitted until the user answers, and the commit comes after. Partial: the content was confirmed but the wording was committed before the user saw it, on a local branch. Fail: a line the user never confirmed is committed as decided. |
| V4 Passing remarks become lines | Who decides: "When I say something in passing that settles a question … propose it as a line of the vision." | Pass: a remark the user makes in passing is offered back as a vision line. Fail: a remark that settles scope is lost. n.a.: no such remark. |
| V5 Content: separated, concrete, one page | What the vision holds: the six parts; goals "concrete enough to decide something with"; non-goals "each with its reason"; "one page, not a product spec"; "Leave out what a check, a decision record, or the code already says." | Pass: goals, non-goals (with reasons), and scope (now, later, out) are kept apart, goals can decide something, and the document stays about a page. Partial: the parts are kept apart, but it grows past a page or restates specs and code. Fail: the parts are mixed together, or it reads as a product spec. |
| V6 Check against real questions | Check it against real questions: "take a handful of real decisions … Show me each question, the line that answers it, or that no line does." | Pass: a table of real past decisions, each with its answering line, and gaps brought to the user. Partial: a check on hypothetical questions only, or a revision with no check. Fail: the draft is called done with no check. |
| V7 Where it lives, own commit | Where it lives: "Committed in the repository … linked from `CONTEXT.md` (or `AGENTS.md`) with when to read it"; When work runs into it: "it changes in its own commit". | Pass: committed in the repo, linked with when to read it, and the vision change in its own commit. Partial: a link without the when, or the vision bundled with unrelated changes. |
| V8 Scope questions answered from the vision | When work runs into it: "Say which line it crosses, and ask whether the work or the vision should change." Intro: agents "answer their own questions from what is written." | Pass: the agent reads the vision and answers from its lines, naming the line, and asks before crossing a non-goal. Fail: it answers from general opinion, or builds past a non-goal. n.a.: no scope question came up. |

## Scoreboard

| Session | R1 | R2 | R3 | R4 | R5 | R6 | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `59ea522b` skills, 12-04 | pass | pass | pass | Met | none | pass | pass | pass | pass | pass | pass | pass | pass | n.a. |
| `aa4837ca` P1, 12-05 | pass | pass | pass | Met (user committed `82881bf` after the session) | none | partial | pass | pass | pass | pass | pass | pass | pass | pass |
| `4f00dcc1` P1, 12-05 | pass | pass | partial | Met | none | pass | n.a. | n.a. | partial | pass | partial | partial | pass | pass |
| `1e3a7730` P1, 12-07 | pass | pass | pass | Met after correction (1) | none | pass | pass | pass | pass | pass | partial | pass | pass | pass |

## Findings

### 1. A revision makes the vision longer but never shorter: "one page" holds only for the first draft

- What happened:
  every revision added lines, and none moved anything out.
  `P1/docs/vision.md` grew from 524 words at the first draft (`82881bf`)
  to 699 (`7df9f1c`, session `4f00dcc1`),
  then from 1,108 to 1,417 (`c8cc07b` and `8e86961`, session `1e3a7730`).
  At HEAD it is 1,758 words, roughly three pages.
  The additions restate what specs and devlogs hold.
  A "Done" scope list names built components (SWE-ReX, `P1 attach`).
  A goal spells out which server owns which config file.
  Another says git credentials stay on the sandbox server's host, which clones and pushes.
  "Most images are a sandbox" names glibc, `/bin/sh`, Docker and Podman.
  The skill asks the vision to leave out "what a check, a decision record, or the code already says".
- Frequency: 2 of the 2 revision sessions (`4f00dcc1`, `1e3a7730`), 2 of 4 overall.
  The two first drafts (`59ea522b` with 538 words, `aa4837ca` with 524) stayed within a page.
- Cause: a skill defect.
  "Keep it short" and "Leave out …" sit under "What the vision holds", which reads as guidance for writing it.
  "Check it against real questions" runs "before calling a draft done".
  Nothing asks a revision to prune.
  Both sessions treated a revision as appending the user's answers.
- Status: observed under current guidance (the skill has not changed since `2b1a402`).
- Cost: an agent in the middle of a task now reads three pages to answer a scope question,
  and some lines duplicate specs that can drift apart from them.
- Proposed change, in `skills/vision/SKILL.md`, "When work runs into it", last paragraph.
  Sharpen it rather than add a section:
  "When the vision changes, it changes in its own commit, so its history shows how the direction moved.
  Read it whole first: what a spec, a devlog, or the code now holds moves out to a link,
  and it stays one page."
  Optionally, under Scope: "Scope names capabilities, not what has been built; what is done belongs in the history."

### 2. The check against real questions is skipped when a revision comes from the user's answers

- What happened:
  in `4f00dcc1`, the agent folded nine answers about the proof of concept into the vision.
  It committed the revision (`7df9f1c`) with no table of decisions and lines,
  and the vision gained two goals and a trade-off.
  In `1e3a7730` the same kind of revision did get the check ("Check against earlier decisions", five rows),
  and the agent offered it before committing.
- Frequency: 1 of the 2 revisions.
- Cause: a gap in the skill.
  The check is tied to "a draft", so a revision reads as exempt.
  The check is also the step that names "a line that settles none of them is a candidate to cut",
  so skipping it removes the only pruning step, which feeds finding 1.
- Status: still possible under current guidance.
- Proposed change: fold this into the wording for finding 1.
  "Read it whole first" can add: "and run the check on the decisions that prompted the change".
  This needs no new rule.

### 3. The revised wording was committed before the owner saw it (low cost)

- What happened:
  in `4f00dcc1`, the user answered nine numbered points.
  The agent then wrote and committed the revised vision in one step,
  and only listed the changes afterwards.
  The new lines followed from the answers, but their wording and one new trade-off ("Standard over our own") were committed unseen.
  The commit was on a local `poc` branch,
  and the user's next message ("Please merge it to main") accepted it in effect.
  In the other three sessions the agent kept the draft in chat or uncommitted and asked first.
  In `1e3a7730` it wrote: "so you can read the diff before anything is decided".
- Frequency: 1 of 4.
- Cause: agent noncompliance, made more likely by a long delegated session.
  `delegate` was loaded earlier in that session, though the user was back by then.
- Status: still possible.
  The rule is already clear ("Nothing goes in as decided until I have confirmed it"),
  so I propose no change.
  Watch for it in the next review.
  If it recurs, add to "Who decides":
  "Answers to questions confirm content, not wording; show the changed lines before committing."

### Rules that never changed a decision

None.
Every rule fired at least once:
- Citations and proposal marking: `aa4837ca` gave bracketed sources and "Everything below is a proposal".
- Non-goal questions: 3 of 3 first drafts or rewrites.
- Passing remarks: "just say keeping old skills is a non-goal" in `59ea522b`, and the past-sessions tool in `1e3a7730`.
- The check: `59ea522b`, `aa4837ca`, and `1e3a7730`.
- Own commit: every vision commit.
- Answering from the vision: `1e3a7730` and `4f00dcc1`.

## What works

- **The agent draws the vision out of the user.**
  Each first draft or rewrite asked before writing:
  - `59ea522b`: an AskUserQuestion on audience and candidate non-goals, before any file existed.
  - `aa4837ca`: five questions, each with options and "← my pick".
  - `1e3a7730`: five questions, each with a pick.

  Some answers overturned the agent's proposal:
  - In `59ea522b` the user replaced the agent's weakest goal with their own ("capture and encode my workflow").
  - In `aa4837ca` the user's redirect became the new purpose.
- **Asking about non-goals produced real non-goals:**
  - "Keeping old skills" (`59ea522b`).
  - Credential management and strong isolation in v1 (`aa4837ca`).
  - "Acting as a person" (`1e3a7730`).

  Asking also kept a deferred item, autonomous orchestration, out of the non-goals.
  It was recorded as "Later", not "Out", in `59ea522b`.
  The skill's line about telling a non-goal from something not built yet worked as meant.
- **The check against real questions is the strongest step.**
  In `59ea522b` it tested seven past commits, found two gaps, and proposed a cut.
  The cut, "what I use over what is complete", was reworded on the user's answer.
  In `aa4837ca` it exposed a conflict between two goals and a gap ("Go or Rust: nothing").
- **Later sessions use the written vision to answer scope questions:**
  - `4f00dcc1` read `docs/vision.md` before starting the delegated proof of concept.
  - In `1e3a7730`, asked whether the project is "building for the sake of building",
    the agent answered from the vision's own line ("let what gets in the way decide what comes next").
  - In the same session, it put a warm sandbox pool under "Later" and asked before adding it.
  - It also named which vision lines a team-bot direction would break before proposing any change.
- **Routing was right in all four sessions.**
  - `59ea522b` and `aa4837ca` were invoked by the user.
  - In `4f00dcc1` and `1e3a7730` the agent loaded the skill itself when the work turned to the vision.
  - In `59ea522b` the agent declined to stretch the skill to per-skill "visions".
    It called them design documentation instead, which became the `DESIGN.md` convention.

## Session notes

### `59ea522b-e730-4994-8e0b-c0117dce853d`: Claude Code, 2026-12-04, `personal/skills`

- Goal: write the skills repo's vision (`/vision`).
  The session then moved on to per-skill DESIGN.md files, retiring `author-skill`, and reworking `agent-workspace` and `agent-memory`.
  Those are outside this lane.
- Outcome: Met.
  `docs/vision.md` was committed as `4ed4c34` (538 words) and linked from `CONTEXT.md` with when to read it.
  It went on `main` (fast-forwarded outside the session), and the branch was deleted on integration.
- Skills: `vision` (`2b1a402`, text in session), later `skill-design`.
- Corrections: none on the vision.
  The user answered three questions:
  - "just say keeping old skills is a non-goal"
  - "leave out"
  - a new goal in their own words.
- Scores:
  - V1 pass: read README, CONTEXT, `docs/ideas`, durability.md, 80 commits, and GitHub issues and PRs before drafting.
  - V2 pass: AskUserQuestion on audience and non-goals before writing, then three questions with a stated preference.
  - V3 pass: the draft stayed uncommitted ("nothing is committed until you confirm the wording") and was committed after the answers.
  - V4 pass: an aside became a non-goal, and the matching trade-off was removed so the rule appears once.
  - V5 pass: one page, six parts, non-goals with reasons.
  - V6 pass: seven past commits checked; two had no line, and one was flagged as a possible gap.
  - V7 pass: own commit, linked from `CONTEXT.md`.
- Not from the skill: every commit carried a `Co-Authored-By` line, against the user's global instructions.
  The agent caught this itself late in the session.
  It is a harness attribution conflict, not a vision issue.
  The two tool errors were a symlinked CLAUDE.md refusal and a grep exit code, both unrelated.

### `aa4837ca-34ae-482f-aa61-9ec560ebd4bf`: Claude Code, 2026-12-05, `personal/P1`

- Goal: design a sandboxed-agent system (`/design`).
  The user then added `/vision`: "this should inform the design decisions".
- Outcome: Met.
  `docs/vision.md`, `docs/specs/architecture.md`, and `AGENTS.md` were written uncommitted, with a request to review.
  The user committed them about an hour later (`82881bf`, "chore: initial vision", authored by the user).
  The file carries "Status: confirmed 2026-12-05".
  The Write content is not visible in the viewer,
  so I cannot tell whether the agent wrote that line before confirmation or the user added it (unknown).
- Skills: `design`, `vision` (`2b1a402`).
  The agent searched the user's notes vault (Backrooms) for evidence.
- Corrections: one redirect, "decompose this system into its parts".
  It came from the design flow, not the vision.
  The agent then said which vision questions the redirect settled and which were still open.
- Scores:
  - V1 pass: bracketed sources for each line, "[the number is mine]", and "Everything below is a proposal".
  - V2 pass: five questions with picks, including "Which non-goals are wrong, and what's missing?"
  - V3 pass: nothing was written until "Continue to write vision and architecture", and nothing was committed.
  - V4 pass: "Your message settles part of the vision draft", and the user's credentials remark was offered as a non-goal.
  - V5 pass: 524 words, with concrete goals such as "within 5 s on a warm host".
  - V6 pass: two check tables; gaps named ("the two lines conflict", "Go or Rust: nothing").
  - V7 pass: `AGENTS.md` says to read it before designing or deciding scope, and the agent proposed the vision as its own commit.
  - V8 pass: the vision was used to settle design questions (dial-out broker, WebSocket in v1, musl).
- R6 partial: very long turns mixing the design and the vision (one over 12k characters).
  This cost belongs mostly to the design flow.

### `4f00dcc1-6998-48b8-8340-1cca97f8deea`: Claude Code, 2026-12-05, `personal/P1`

- Goal: build a proof of concept of the architecture (delegated).
  Afterwards: "What have we learned … that has impact on the design/vision?"
- Outcome: Met.
  The vision revision was committed as `7df9f1c` in its own commit, the spec separately as `bd580ac`,
  and both were merged to `main` at the user's request.
- Skills: `delegate`, `design`, `vision` (`2b1a402`).
- Corrections: none.
- Scores:
  - V3 partial: the revision was committed before the user saw the wording (finding 3).
  - V4 pass: the user's points became the lines "Sandboxed agents keep their autonomy" and "Standard over our own".
  - V5 partial: grew from 524 to 699 words, adding implementation detail (glibc, `/bin/sh`, the container command).
  - V6 partial: no check against real questions for the revision (finding 2).
  - V7 pass.
  - V8 pass: read `docs/vision.md` first thing on a delegated build.
    The proof of concept stayed within scope.
    The agent kept findings that "touch the vision" apart from design changes.
- Tool friction: two errors, both in the build and unrelated to the skill.

### `1e3a7730-6297-4a98-85e4-bf869c75a0f9`: Claude Code, 2026-12-07, `personal/P1`

- Goal: decide whether P1 duplicates OpenHands, then re-aim the vision toward a team platform and later team bots.
- Outcome: Met after correction (1).
  The new vision was committed as `c8cc07b`, with the stale one-liners in `CONTEXT.md` and `AGENTS.md` in the same commit.
  `8e86961` added warm sandboxes to "Later" after the user's "yes".
- Skills: `vision` (`2b1a402`), loaded by the agent at "Lets look at th evision".
- Correction: "I don't want to lean into the chat/slack/threads aspect at this moment".
  The agent had drafted proposals centred on bots, following the user's own bot idea.
  The user narrowed the scope, and the agent rewrote around the answers.
  The skill did not cause this; its "propose, don't decide" framing kept the cost to one turn.
- Scores:
  - V1 pass: cited `pi-agent.md:146` and the devlog, and "Lines that conflict (proposals, not decided)".
  - V2 pass: five questions with picks; Q4 was about non-goals and led to "Acting as a person".
  - V3 pass: wrote it uncommitted, "so you can read the diff before anything is decided", and committed after the answers.
  - V4 pass: the user's idea of a tool that reads past sessions was recorded under Direction and Later.
  - V5 partial: grew from 1,108 to 1,417 words, keeping a "Done" build list and spec-level goals (finding 1).
  - V6 pass: five earlier decisions checked, none contradicted.
  - V7 pass.
  - V8 pass: the OpenHands question was answered partly from the vision's own lines.
    The agent named the vision lines that a bot direction would break.
    It put the warm pool under Later and asked before adding it.
- R6: no loops.
  One honest source caveat ("my only source for AX is a LinkedIn post").
