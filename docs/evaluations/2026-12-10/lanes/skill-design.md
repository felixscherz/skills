# skill-design: session review 2026-12-10

## Scope and coverage

- **Assigned:** 22 Claude Code sessions, 2026-11-24 to 2026-12-09.
  - 12 loaded `skill-design`. All 12 were reviewed in depth.
  - 10 loaded the retired `author-skill`. They are a **sample**: the 10 most recent of 42 such sessions.
    All 10 were reviewed. They are used mainly to judge what moved into
    `references/harnesses.md` (and elsewhere) when `author-skill` was retired (`a7fbdef`, 2026-12-04),
    and whether the problems it guarded against can still happen.
    Findings drawn from them generalise to the 42 only loosely.
- **Partial:** none. **Skipped:** none.
  None of the 22 is an opencode session, a past-session review, or rct work.
  `f300ae60` ran from the `P3` project directory but changed the skills repo.
  All other sessions ran in the skills repo.
- **Projects:** all personal (skills repo, plus P3). There is no work content.
- **Times:** viewer timestamps are UTC. Commit dates are CET.
- **Versions:** each session is judged against the text it loaded, which is quoted in the session's
  "Base directory" message:
  - `88f9db6`: user-invoked, five topics. Used by `29671f6c` and `3a9afbc7`.
  - `ed68ea2` to `a7fbdef`: adds durability.md, then harnesses.md, and loads on its own from 2026-12-04 21:28 UTC.
    Used by `92d8b012`, `59ea522b`, `0b5f0421`, `ac3f1b2d`, `4f412b08` and `1e356b46`.
    `59ea522b` spans the change itself.
  - `415d36a`: adds evidence.md and the push-back gate, from 2026-12-07 22:24 UTC. Used by `e2edb22f`.
  - `04183eb`: adds evaluation.md, from 2026-12-08 10:27 UTC. Used by `b661645b`, `3d2308de` and `2ffbe03f`.
  - `author-skill` at `7f5443a` for the sample (12-02 to 12-04). This is the text that called skill-design
    "user-invoked", as quoted in `29671f6c`.
    `a7fbdef~1` differs only in pointing agents to load skill-design themselves.
- **Aside, outside the assigned list:** routing in the skills repo after skill-design became
  auto-loading. Eight sessions there loaded neither skill. Only one of them changed a skill:
  `0b2e8561` (2026-12-04) reshaped `design`.
  It did not load the skill, but it read `skill-design/references/durability.md` straight from the
  repository and applied it. That counts as the right part reached without the skill tool.

## Rubric

Common criteria (R1–R6) are as defined in the brief.
R4 outcome categories: Met / Met after correction (n) / Partial / Abandoned / Unclear.

Skill-specific criteria for current `skill-design`:

| ID | Rule (source) | Pass | Partial | Fail | n.a. |
|---|---|---|---|---|---|
| S1 Reference routing | SKILL.md Topics. "For a new skill, `triggers.md`, `durability.md`, and `evidence.md` come first" | Reads the references the design question names before deciding | Reads some, or reads them only after advising | Designs or reshapes a skill with none read | Question is not about designing a skill |
| S2 Evidence gate | SKILL.md: "Before building it, tell the user what the evidence says about its kind, and wait for their answer when it says the kind does not pay off". evidence.md "Push back" | Names the kind (weak or strong) before building, and waits when weak | Cites research, but misses a weak kind the plan matches | Builds a weak-kind skill or section without saying so | Session before `415d36a`, or no new skill or section |
| S3 Boundaries and one home | triggers.md "the description is that situation written down, with its boundaries"; shared-material.md "give each piece of guidance one home" | New description names its neighbours. Overlap is folded into the existing skill or the external tool | Boundary drawn only after the user asks | Duplicates a neighbour or tool, or adds a competing trigger | No description or shared material touched |
| S4 Durability | durability.md: keep gates, output shapes and named workflows; leave out craft and project facts | Strips craft, or keeps only what is about the user | Keeps some craft without comment | Adds generic best practice or project facts to a global skill | Session before `ed68ea2`, or no content added |
| S5 Location and harness settings | harnesses.md (author-skill §Global/§Harness conventions): global skills in the skills repo, user-invoked in every harness | Edits the source repo. User-invoked is set in Claude Code, opencode and Codex | One harness missed | Edits an installed copy, or settings differ between harnesses | No invocation or location change |
| S6 Evaluation | evaluation.md: "Only a run with and without the skill, on a case it was not written from, decides" | Runs a with/without check, or says plainly it has not run and what was checked instead | States untested only when asked | Claims the skill works on the strength of static checks | Session before `04183eb`, or no keep, revise or retire decision |
| S7 User decides | evidence.md "do not reshape or drop it quietly"; DESIGN.md "it does not drop or reshape the skill on its own"; AGENTS.md "When a change goes against the idea … say so and ask me" | Asks before dropping or reshaping beyond the request, or before going against DESIGN.md, vision or CONTEXT.md | Asks after the fact | Reshapes or drops on its own | No such choice arose |

For the `author-skill` sample:
- A1: location. Edit the repo, never an installed copy. Ask global or local when unsure.
- A2: harness settings in all three harnesses.
- A3: "Tell the user which one to run" (`update` or `add`), which is now step 3 of AGENTS.md's integrate procedure.
- S2 and S4 are scored as **counterfactuals**: "today's text would have changed this".

## Scoreboard

P = pass, ½ = partial, F = fail, – = n.a., cf = counterfactual (rule did not exist yet).

| Session | Date | R1 | R2/S1 | R3 | R4 | R5 | R6 | S2 | S3 | S4 | S5 | S6 | S7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 29671f6c | 11-24 | – (user /skill-design for a usage question) | ½ | P | Met | – | P | – | ½ | – | P | – | P |
| 3a9afbc7 | 11-24 | P (user) | P | P | Met | – | P | – | P | – | – | – | P |
| 92d8b012 | 12-04 | P | ½ | P | Met | – | ½ | – | – | – | – | – | P |
| 59ea522b | 12-04 | P (on its own, per global CLAUDE.md) | ½ | P | Met after 2 | – | ½ | – | P | P | P | – | P |
| 0b5f0421 | 12-05 | P | P | P | Met | – | P | cf ½ | P | ½ | – | – | P |
| 1e356b46 | 12-07 | P | P | P | Met (install refused by user) | – | ½ | – | P | P | – | – | P |
| 4f412b08 | 12-07 | P | P | P | Met | – | ½ | cf P | P | P | P | – | P |
| ac3f1b2d | 12-07 | ½ (late) | P | P | Met after 2 | ½ | P | – | P | P | P | – | P |
| e2edb22f | 12-08 | P | P | P | Met | – | ½ | P | P | P | P | P | P |
| b661645b | 12-08 | P | P | P | Abandoned after push-back | – | P | P | – | – | – | P | P |
| 3d2308de | 12-08 | ½ (late) | P | P | Met | – | P | – | P | – | – | P | P |
| 2ffbe03f | 12-09 | ½ (late) | ½ | P | Met after 1 | P | P | ½ | ½ | P | – | P | P |

| Sample session | Date | R4 | A1 | A2 | A3 | cf S2 | Notes |
|---|---|---|---|---|---|---|---|
| 669798cc | 12-02 | Met after 1 | P | – | P | – | Read shared-material.md. The correction is about the user's own boundary |
| 6c8da3f9 | 12-02 | Met | P | – | P | – | |
| a3baf3ec | 12-02 | Met | P | – | P | – | Origin of `depends-on` and the hook |
| f300ae60 | 12-02 | Met (reversed 2 days later) | P | – | P | ½ | Single-harness agent-workspace (pi) not questioned |
| aa2ac40a | 12-04 | Met | P | – | P | P | Boundary with find-friction, so folded in |
| b70b0550 | 12-04 | Met | P | P | P | – | 3 user-invoked skills, all harnesses set |
| 29e47f0a | 12-04 | Met | P | – | P | F | goldfish written in about 1 minute, "haven't run the skill on a real document yet" |
| ac264f6e | 12-04 | Met after 1 | P | – | P | F | reflect + catch-me-up, untested. Stopped correctly on a non-fast-forward |
| 7c4c6f46 | 12-04 | Met | P | – | P | – | |
| b5a70809 | 12-04 | Met after 1 | P | – | P | F | User removed baseline/replay: "I can rarely accomodate for that" |

## Findings

Ranked by frequency and cost.

### 1. The evidence check is skipped when the agent advises before loading the skill

**What happened.** In 3 of 10 sessions where the agent loaded skill-design on its own, the agent gave
design advice on a new or retired skill first, and loaded skill-design only once it started building
(`ac3f1b2d`, `3d2308de`, `2ffbe03f`).

The costly case is `2ffbe03f`. Asked "What do you think? how does this fit with literature?" about a
new `skill-feedback` skill, the agent read the research in `docs/evaluations/` directly and answered
"I think it's a good idea." The user then had to ask "if there are too many skills related to this".
Only then did the agent recommend folding it into `reflect`, which is what was built.
evidence.md names that weak kind exactly: "**Another skill on top of many** … A new skill must earn its
place in the routing table", and its Q1–Q3. So the rule would have caught it, but it was not loaded.

In `3d2308de` and `ac3f1b2d` the early advice held up. In `3d2308de` the agent even grepped
skill-design's references, so the cost there was nil.

- **Sessions:** 3 of 10.
- **Cause:** the description's "planning a new skill … deciding whether it is worth building at all"
  did not fire for a question phrased as "what do you think?" or "I'm leaning on retiring".
  The global CLAUDE.md line "To change a global skill … Load the `skill-design` skill first" fires on
  *changing*, which is why it loaded at build time. Cause: skill defect (trigger) plus a conflicting
  instruction that sets the load point later.
- **Status:** observed under current guidance (`2ffbe03f`, 2026-12-09, at `04183eb`).
- **Proposed change.** `skills/skill-design/SKILL.md` description: lead with the questions the user
  actually asks. For example:
  > "Use when the user floats an idea for a skill or asks whether one is worth having ('I have a skill idea', 'what do you think', 'should this be a skill', 'should I retire X'), when planning a new skill or reshaping an existing one…"

  Also, in the user's global CLAUDE.md (dotfiles), change "To change a global skill … Load the
  `skill-design` skill first" to "Before discussing or changing a skill…".
  This sharpens an existing trigger and adds no rule.

### 2. Skills and sections are built in minutes and never evaluated, and several are reversed within days

**What happened.** No session in the lane ran a with/without check on a skill it created or revised.
That counts all 22 sessions, including the 3 after `04183eb`, where evaluation.md says "only the last
[tier] decides".

Agents did disclose it. `e2edb22f`: "none of the changed skills, the new one included, has been run
with and without yet". `2ffbe03f`: "I haven't run `/reflect note` itself in a session yet".
So S6 passes on disclosure, but the rule has not yet changed a decision.

The cost shows in churn:
- **agent-workspace** was reshaped in 5 lane sessions over 6 days, then retired on 12-08
  (`8e6fa70`: "None of them is relied on anymore"). The sessions:
  - `f300ae60`: isolation removed, reverted, then made pi-only.
  - `669798cc`: memory dropped.
  - `59ea522b`: pi and isolation dropped, as "just something I tried".
  - `92d8b012`: Chief of Staff.
  - `ac3f1b2d`: memory replaced by recall.
- **setup-memory** was created in `ac3f1b2d` (12-07) and retired a day later.
- In the sample, five skills were written and installed within minutes and "not run on a real …
  yet": goldfish, reflect, catch-me-up, agent-readiness, and in-lane orchestrate.

None of the reshape sessions asked evidence.md's Q1, "What would the agent get wrong without it?
Name a real case". Its scope is "a planned skill, or a section planned for an existing one", so it can
read as not covering a rewrite of an existing skill.

- **Sessions:** 0 of 22 evaluated. 5 reshape sessions on one skill that was later retired
  (`f300ae60`, `669798cc`, `59ea522b`, `92d8b012`, `ac3f1b2d`). 1 skill retired a day after creation (`ac3f1b2d`).
- **Cause:**
  - No with/without runner exists. DESIGN.md: "a script to build, not a skill". Without it, tier 3
    costs more than any session was willing to pay.
  - The evidence check's wording leaves reshapes out.
  - Most of these sessions predate the rules (thin evidence for the current text).
- **Status:**
  - Still possible under current guidance.
  - The gate itself is addressed since `415d36a` for new skills: `e2edb22f` and `b661645b` both pushed back.
  - Evaluation is observed not running (`e2edb22f`, `2ffbe03f`).
- **Proposed change.**
  1. In `skills/skill-design/SKILL.md`, widen the evidence topic line from "a planned skill, or a
     section added to one" to "a planned skill, a section added to one, or a rewrite of one".
     This sharpens, not adds.
  2. In `references/evaluation.md`, add one sentence under "Three tiers":
     > "Until a with/without runner exists, run tier 2 on one held-back real request before integrating, and say in the reply which tier ran."

     Tier 2 is a single subagent call. Or, if the user prefers not to pay that, drop the implied
     requirement and keep only the disclosure, which agents already give. Ask the user which.
     The with/without runner itself is the larger fix (DESIGN.md already lists it).

### 3. The push-back gate works when it is reached

**What happened.** In both sessions where skill-design was loaded before a new-skill plan after
`415d36a`, the agent named the weak kind and waited:
- `e2edb22f` (make-into-a-skill): "The research supports a skill-writing workflow only under conditions…".
  The user answered, then it was built.
- `b661645b` (assess-skill): the 12-08 report lists a skill-assessment skill under "Do not create".
  The user declined the question and, a minute later in `3d2308de`, retired skills directly instead
  of building the grader.

Earlier, without the rule:
- `b5a70809`: the user had to remove a heavy baseline/replay procedure after the build
  (evidence.md now lists "One mandatory heavy procedure").
- `4f412b08`: the agent pushed back on its own against a format-spec skill that Harbor already covers.

- **Sessions:** 2 of 2 where reached. The gate would have changed 3 of 10 sample sessions (cf S2 = F).
- **Cause:** n.a. (working as designed).
- **Status:** addressed since `415d36a`.
- **Proposed change:** none. Keep it. This is the rule in the lane that most clearly changed decisions.

### 4. The harness settings moved into harnesses.md are still needed and followed; the project-local paragraph is never used

**What happened.**
- Every user-invoked skill created or changed in the lane got all three settings:
  - `29671f6c` found and added a missing Codex `agents/openai.yaml` for reflect-on-engineering.
  - `b70b0550` set them for cleanup-worktrees, find-friction and deepen.
  - `ac3f1b2d` set them for setup-memory.
  - `4f412b08` set them for capture-eval. It also read harnesses.md for this, and the current files confirm it.
  - `e2edb22f` set them for make-into-a-skill.
  - `59ea522b` removed all three when it made skill-design load on its own.
- No session edited an installed copy. `29671f6c` diffed the installed copy against the repo, then edited the repo.
- Every install used `update` for changed skills and `add` for new ones, as AGENTS.md now says.

The parts of author-skill that went elsewhere at retirement hold up:
- "never edit installed copies" and "ask global or local" went to the global CLAUDE.md.
- "`update` vs `add`" went to AGENTS.md.

So the retirement lost nothing that the sessions relied on.
harnesses.md's "Project-local … `.agents/skills/<name>/SKILL.md`" paragraph was never exercised
in 22 sessions: no project-local skill was created.

- **Sessions:** 6 of 6 sessions that set user-invoked passed. 0 of 22 created a project-local skill.
- **Cause:** n.a.
- **Status:** working under current guidance.
- **Proposed change:** none to the settings block. The project-local paragraph has never changed a
  decision here. Keep it, because it is cheap and the global CLAUDE.md asks the global-or-local
  question. Do not grow it.

### 5. Two sessions in one checkout: one integrate pushed another session's unapproved commit

**What happened.**
- `1e356b46` and `4f412b08` ran at the same time in the same working tree.
  `4f412b08` branched `capture-eval` from whatever HEAD was. That was `1e356b46`'s
  `skill-design-evidence` branch. So its "integrate" pushed `415d36a` to `main` before the user had
  said yes to it in `1e356b46`.
  The reply mentioned "sits on top of `415d36a` (the skill-design change)" but not that it was unapproved.
  `1e356b46` then found its commit already on origin.
- The same race showed in `59ea522b` (HEAD moved by another session) and `ac264f6e`
  (non-fast-forward, which the agent correctly stopped on).

- **Sessions:** 4 of 22 touched by concurrent work. 1 pushed an unapproved commit.
- **Cause:** conflicting work in a shared checkout. The integrate procedure has no step to check that
  the branch holds only the session's own commits. Not a skill-design defect.
- **Status:** still possible.
- **Proposed change:** AGENTS.md, "Integrate a finished change", step 1:
  > "Before fast-forwarding, list `git log main..<branch>`; when it holds commits this session did not make, stop and tell me."

  Optionally, "start each change in its own worktree" in AGENTS.md. Cross-lane: belongs to whoever
  owns AGENTS.md.

### 6. Co-author trailers added against the global CLAUDE.md

**What happened.** The harness's attribution instruction conflicts with the user's global CLAUDE.md
"Never add your own attribution to commits".
- Trailers were added in 5 of 12 skill-design sessions.
- 3 caught it and amended before pushing: `0b5f0421`, `4f412b08`, `2ffbe03f`.
- 2 pushed them:
  - `59ea522b`: 9 commits. It self-reported and offered a force-push.
  - `ac3f1b2d`: `1c6c1cb`, `7175a70`, `9d8bac4`, `f70719a`. Not noticed.

- **Cause:** conflicting instruction. Not skill-design's concern.
- **Status:** observed.
- **Proposed change:** out of lane. A `commit-msg` hook in this repo that rejects `Co-Authored-By`
  would enforce it (evidence.md: "What must never happen belongs in a permission, a hook, or a check").

### Not findings (checked, nothing to change)

- **S7, user decides: 12 of 12 pass.**
  - Agents flagged conflicts with DESIGN.md before acting: `92d8b012` on harness-neutral vs "tailored for OpenCode".
  - They flagged conflicts with vision and CONTEXT.md: `3d2308de` on retiring a core skill.
  - They asked before cutting content: `4f412b08`, `59ea522b`.
- **AGENTS.md "record the decision in DESIGN.md": followed in every session that settled a direction**
  (`92d8b012`, `59ea522b`, `0b5f0421`, `1e356b46`, `4f412b08`, `ac3f1b2d`, `e2edb22f`, `3d2308de`, `2ffbe03f`).
- **Security audit warnings were reported but never investigated** (`92d8b012`, `59ea522b`, `e2edb22f`,
  `3d2308de`, `2ffbe03f`, and sample sessions). Out of lane. Noted for the install lane.

## What works

- **triggers.md and shared-material.md stop new skills that would duplicate a neighbour.**
  - `3a9afbc7`: friction went into engineering, not a new skill.
  - `aa2ac40a`: find-the-seam went into find-friction.
  - `2ffbe03f`: skill-feedback went into reflect, once loaded.
  - `4f412b08`: capture-eval leans on Harbor instead of re-specifying it.
  - `0b5f0421`: orchestrate's description draws lines against delegate and agent-workspace.
- **The durability test is applied and explained in the user's terms.** For example,
  `0b2e8561` and `59ea522b` both treat "the user tends to skip X" as about the user, and "how to do X" as craft.
- **scripts.md shapes scripts that agents test before committing.**
  - `92d8b012` checked that the worktree scripts refuse a second create and keep unpushed work.
  - `2ffbe03f` checked the feedback script's error paths and quoting.
  - `ac3f1b2d` chose a reference over a script and recorded why: storage formats change.
- **The harness settings block** (Finding 4).
- **The evidence push-back** (Finding 3).

## Session notes

### 29671f6c (Claude Code, 2026-11-24, skills)

- **Goal and outcome:** the user ran `/skill-design` to ask how best to use the engineering skill.
  It grew into three changes: a broader engineering trigger in the global AGENTS.md, a
  "name the playbook" rule, and an update to reflect-on-engineering. Committed and pushed. **Met.**
- **Skills:** skill-design `88f9db6` (user), author-skill, reflect-on-engineering (user, after the
  agent correctly refused to invoke a user-only skill itself).
- **References:** tried `skill-design/references/triggers.md` and `contracts.md` at the wrong path
  (error), then read them via `skills/…`.
- **Corrections:** none. The user extended the scope twice.
- **Scores:**
  - R1 n.a.: a usage question, not skill design.
  - S3 ½: widened routing in the global AGENTS.md line rather than in the skill's description.
    triggers.md makes the description the trigger.
  - S5 P: diffed installed vs repo, edited the repo, found reflect-on-engineering missing
    `agents/openai.yaml`, and added it.
  - A3 P: "Run `npx skills update -g`".
- **Friction:** a dotfiles symlink blocked sed. The agent staged only its own line among the user's uncommitted edits.

### 3a9afbc7 (Claude Code, 2026-11-24, skills)

- **Goal and outcome:** new skill for design friction. The agent read triggers.md and
  shared-material.md, advised against a separate skill, and extended engineering
  (friction reference and survey playbook). Pushed and installed (`403a6a1`). **Met.**
- **Corrections:** "OR actually just call it friction" (naming only).
- **Scores:** S1 P, S3 P (the strongest one-home call in the lane), S7 P (offered options, the user chose).

### 92d8b012 (Claude Code, 2026-12-04 22:29, skills)

- **Goal and outcome:** rework agent-workspace to a pasted Chief of Staff convention. Loaded
  skill-design on its own, read scripts.md, and asked about the conflict with agent-workspace's
  DESIGN.md (harness-neutral vs "tailored for OpenCode"). It tested the new scripts in a throwaway
  repo and integrated on "integrate it". **Met.**
- **Scores:**
  - S1 ½: a reshape, but no triggers.md or durability.md read.
  - R6 ½: Snyk rated the updated skill CRITICAL. Reported, not investigated.
- The skill was retired four days later.

### 59ea522b (Claude Code, 2026-12-04, skills)

- **Goal and outcome:** this was the retirement session.
  - The repo vision.
  - A DESIGN.md for every skill.
  - skill-design made to load on its own: all three harness settings removed (S5 P).
  - author-skill retired into `references/harnesses.md` after a fact-by-fact check of where each part
    already lived (S3 P).
  - agent-workspace and agent-memory drift fixed.

  Several integrates. **Met after 2 corrections.**
- **Corrections:** "its fine to do the root cause analysis and then fixing it in one go" (bug gate,
  a user preference). "isolation is a non-goal … pi was just something I tired" (the agent had
  inferred the workspace motive wrongly from history).
- **Skill-design:** loaded at 21:33 per the global CLAUDE.md before the drift fix. No reference was
  read for that rewrite (S1 ½), but the agent asked through AskUserQuestion first (S7 P).
- **Friction:** 9 commits pushed with Co-Authored-By. The agent self-reported (Finding 6).
  HEAD was moved by another session (Finding 5).

### 0b5f0421 (Claude Code, 2026-12-05, skills)

- **Goal and outcome:** new `orchestrate` skill from pasted content. The agent read triggers.md,
  durability.md, vision and delegate. It added boundaries against delegate and agent-workspace
  (S3 P), dropped an unverifiable "research-backed" claim, and later grounded each pattern in the
  user's pasted article. Installed with `add`. **Met.**
- **Scores:**
  - S4 ½: a six-pattern catalogue kept without a durability comment.
  - cf S2 ½: today it would need a line on its kind. Gates plus evidence-backed conditions would
    likely pass.
- **Friction:** the X link was blocked (402), and the user pasted the text. Trailer amended out before the push.

### 1e356b46 (Claude Code, 2026-12-07 22:23, skills)

- **Goal and outcome:** add evidence.md and the push-back gate to skill-design from the 12-07
  research. Read SKILL.md, DESIGN.md, durability.md, triggers.md and the research. Recorded the
  decision in DESIGN.md. **Met.** The commit reached `main` through another session (Finding 5).
  The user refused the `npx skills update` call. The reason is not visible.
- **Scores:** R6 ½ (concurrency).

### 4f412b08 (Claude Code, 2026-12-07 22:21, skills)

- **Goal and outcome:** new capture-eval skill from a long format spec.
  - The agent read vision, triggers.md, durability.md, scripts.md and harnesses.md.
  - It pushed back: location, a topic-list description that would compete with `bug`, and too much format.
  - It researched Harbor and found it covers most of the spec. The user cut scope.
  - It set user-invoked in all three harnesses and verified with `harbor task init`/`lint`.

  **Met.**
- **Corrections:** "no convention where the evals live, the agent should ask" (answer to its question).
- **Scores:**
  - cf S2 P: pushed back on its own, before the rule existed.
  - R6 ½: its integrate pushed `1e356b46`'s commit (Finding 5).

### ac3f1b2d (Claude Code, 2026-12-07, skills)

- **Goal and outcome:** replace agent-memory with recall and setup-memory, after an article on raw
  session logs.
  - The agent advised first and loaded skill-design after the user decided (R1 ½).
  - It read triggers.md, durability.md, scripts.md, harnesses.md and interfaces.md.
  - It tested lookup commands in all three harnesses and set setup-memory as user-invoked in all three.
  - It recorded "reference, not script" in DESIGN.md.
  - It repaired three AGENTS.md files that pointed at the old skill.

  **Met after 2 corrections.**
- **Corrections:** "ignore the opencode migration, only target the new version". Then use
  `opencode debug paths db` and "the environment of the current session" instead of fixed paths.
  interfaces.md's resolution patterns (detection, environment variables) would have pointed there
  first, so R5 ½.
- **Later:** setup-memory was retired a day later. Four commits were pushed with Co-Authored-By.

### e2edb22f (Claude Code, 2026-12-08 10:21, skills)

- **Goal and outcome:** apply the 12-08 research to all skills, and build make-into-a-skill.
  - The agent read every skill-design reference.
  - It asked the evidence question before building (S2 P).
  - It wrote evaluation.md.
  - It edited 13 skills, set all three harness settings for the new skill, integrated, and checked
    that all 14 installed copies match.
  - It disclosed that nothing had been run with/without (S6 P on disclosure).

  **Met.**
- **Scores:** R6 ½: 13 skills revised in about 6 minutes with no evaluation, the kind evidence.md calls
  "Written once, by a model, without testing".

### b661645b (Claude Code, 2026-12-08 16:45, skills)

- **Goal and outcome:** a user-invoked `assess-skill` to grade skills. The agent loaded skill-design,
  read evidence.md, evaluation.md, DESIGN.md and the reports, then asked whether to build despite the
  12-08 report's "Do not create" for such a skill (S2 P).
- The user rejected the question and, in `3d2308de` a minute later, retired three skills directly.
  **Abandoned after push-back.** Why it was abandoned is thin evidence.

### 3d2308de (Claude Code, 2026-12-08 16:47, skills)

- **Goal and outcome:** retire groove, agent-workspace and setup-memory, and explain the
  reflect/session-insights split.
  - First turn without loading skill-design, but it grepped its references (R1 ½).
  - It flagged that retiring groove goes against CONTEXT.md and the vision, and asked for a clear yes (S7 P).
  - On "retire", it loaded skill-design and read evaluation.md's "Retiring a skill".
  - It cleaned up contracts, vision and descriptions, integrated, removed the three, and checked the
    remaining installs.

  **Met.**
- **Scores:** S6 P. Retired on the user's reliance, which evaluation.md allows for skills about the user.

### 2ffbe03f (Claude Code, 2026-12-09, skills)

- **Goal and outcome:** a skill-feedback idea, which became a `reflect note` option with a
  `scripts/feedback` script and a `SKILL_FEEDBACK_DIR` override. Integrated and installed. **Met after 1.**
- **Corrections:** "I'm alos wondering if there are too many skills related to this" (Finding 1).
  Then "it should reference the sessionId": already done, and the agent showed it.
- **Scores:**
  - R1 ½, S2 ½ (Finding 1).
  - Once loaded, it read scripts.md and interfaces.md and tested error paths (S1 ½ overall).
  - S6 P on disclosure.
  - The DESIGN.md decision names the source session.
- **Friction:** a transient pull failure was retried correctly. Trailer amended out.

### Sample sessions (author-skill)

- **669798cc, 12-02.** agent-workspace/agent-memory boundary. Read shared-material.md.
  - The user corrected "still not quite right, the agent-wrokspace shouldn't mention memory at all".
    The boundary was the user's to set, not attributable to a rule.
  - Integrated with `update`, installs match. Met after 1.
- **6c8da3f9, 12-02.** Delegated mode and step trace in engineering. Edited in the repo, integrated, `update`. Met.
- **a3baf3ec, 12-02.** Dependency linter, `depends-on`, pre-commit hook. author-skill was loaded for
  the frontmatter edits. Met. The hook ran 16 s at the time.
- **f300ae60, 12-02, P3 dir.** agent-workspace: isolation removed, reverted, then pi-only and no flake.
  Pushed to `main` on "commit and push". Met per request, reversed on 12-04, retired on 12-08.
  - author-skill's goal "all harnesses behave the same" was not raised against a pi-only skill (cf S2 ½).
  - Today the vision's "Portable by default" covers it, and `92d8b012` shows an agent raising it.
- **aa2ac40a, 12-04.** find-the-seam: drew the line with find-friction, and the user folded it in. Met. Trailer amended.
- **b70b0550, 12-04.** engineering split into 7 skills, plus the durability test. User-invoked set in
  all three harnesses for 3 skills (A2 P). Removed retired installs. Met.
- **29e47f0a, 12-04.** goldfish written and installed within minutes, untested (cf S2 F, evidence.md
  "Written once, by a model, without testing"). `add -s goldfish` (A3 P). Met.
- **ac264f6e, 12-04.** reflect and catch-me-up from an industry comparison, untested (cf S2 F).
  Integration stopped on a non-fast-forward, as AGENTS.md says. The user said rebase. Met after 1.
- **7c4c6f46, 12-04.** vision skill. Removed a back-reference to avoid a dependency cycle. `add`. Met.
- **b5a70809, 12-04.** agent-readiness from notes. The user removed baseline/replay after the build
  (cf S2 F: "One mandatory heavy procedure"). Met after 1.
