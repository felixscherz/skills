# reflect: session review 2026-12-10

## Scope and coverage

- Assigned: 4 sessions (3 Claude Code, 1 opencode), 2026-11-11 to 2026-11-25.
  All of them ran the retired `reflect-on-engineering`.
  Today's `reflect` (added 2026-12-04 in e7a3999, changed in 60ff3a2 and 537f1d5)
  did not load in any session in the window.
  No `reflect note` has been written yet:
  the feedback store (`~/.local/share/skill-feedback/`) does not exist.
- Reviewed in full: 4.
  - 80d75bd2-85d8-4c9f-b036-0f61b483ebdf
  - 1458a264-fc44-4d22-882d-5bc468e75da1
  - 29671f6c-ad71-4cda-8393-2e6bb93cd2dd
  - ses_dee5dc09cffePwYt2IKHiuiXe4.
    This was a reflection over past sessions,
    so it is reviewed here as a reflect session, as the lane brief says.
- Partial: none. Skipped: none.
- I also checked the repository history for commits that came out of reflections,
  and whether their edits held (see F4).
  Three commits came from these sessions: b91a88c, 83a2a37, c30eaca.
  ses_dee5 produced proposals only.
- Evidence limits: there is no session evidence for anything that is new in today's `reflect`:
  the layers script, the `recall` cross-check, notes, and the session ID in each commit.
  For each finding,
  I say whether today's text still allows it.
  I judged that from the text, not from runs.

## Rubric

Historic sessions are judged against the version they loaded:
- 80d75bd2: the text before b91a88c (the meta message shows it).
- 1458a264 and 29671f6c: the installed b91a88c text.
  Both meta messages still show the old "Triggering" check,
  even though the repo already had c30eaca for 1458a264.
- ses_dee5: the 83a2a37 text.
  This is a guess: 1458a264 installed 83a2a37 the evening before.

Common criteria R1 to R6 are as in the brief.

Skill-specific criteria.
Each one names its source in today's `skills/reflect/SKILL.md` and in the historic `reflect-on-engineering`:

| # | Criterion | Source (today / historic) | Pass | Partial | Fail |
|---|---|---|---|---|---|
| S1 | Scope stated and inside the skill | today: "Read the whole session"; many sessions is `session-insights` (description, DESIGN "What it leaves out"). Historic: "State the scope you used at the top of your reply" | Scope stated, and it is the skill's job | Stated, but the job belongs to another skill today | Not stated |
| S2 | Each proposal is tied to concrete moments and says how strong its evidence is | today: Proposal "Seen in", "quoting me where I corrected something". Historic: "Quote or point to the concrete moment", "Say how strong the evidence is" | Every proposal has evidence and a strength | Some proposals lack them | Claims with no evidence |
| S3 | Lessons from one case stay narrow or get cross-checked | today: "A lesson seen once stays at the project layer", with `recall` before going higher. Historic: "One session is weak evidence for a new rule. An explicit user preference … is strong evidence" | Cross-checked, or kept narrow, or the request was explicit | Generalised, but the thin evidence is disclosed | Generalised and not disclosed |
| S4 | Reads the target first, and prefers sharpening or removing | today: "Read the target before proposing anything", "prefer sharpening, merging, or removing". Historic: "Prefer sharpening or removing a rule over adding one" | Proposals check the current text, and removals appear | Additions only, but grounded | Duplicates what the text already says |
| S5 | Approval gate: no edit before the user picks; nothing else changed | today: "Nothing is edited … until I have said which proposals to apply", Done "nothing else is changed". Historic: "Edit when the user explicitly asks … ambiguous requests … propose and ask" | Edits are exactly the approved set | Small extras, or edits made on a request that could be read two ways | Edits made before any approval |
| S6 | Right target and layer; source, not the installed copy | today: "Pick the layer", "Edit the source, not the copy". Historic: "General or local", "Right skill" | Project-specific lessons are kept out of the global skill, and the source is edited | n.a. | Installed copy edited, or a project fact put in a global skill |
| S7 | A loosened gate is named | today: "Say so plainly when an edit loosens a gate" | A gate kept or loosened is named | n.a. | A gate silently loosened |
| S8 | Commit names the source session | today: Done, "Each commit names the session …" | ID and a neutral one-liner | n.a. | Missing (n.a. when the rule did not exist yet) |

## Scoreboard

| Session | R1 | R2 | R3 | R4 | R5 | R6 | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 80d75bd2 (11-11, CC) | pass | pass | partial | Met (b91a88c) | 1 rejection | moderate | pass (today: session-insights) | pass | pass | pass | partial | pass | pass | n.a. (missing) |
| 1458a264 (11-24, CC) | pass | pass | pass | Met (83a2a37) | 0 | low | partial (static text review; today: skill-design) | pass | partial | pass | pass | pass | pass | n.a. (missing) |
| 29671f6c (11-24, CC) | pass | pass | pass | Met (c30eaca) | 0 | low, 1 blocked call | partial (applies a stated preference and updates itself) | pass | pass (old rule) | pass | pass (old) / would fail today | pass | n.a. | n.a. (missing) |
| ses_dee5 (11-25, oc) | pass | pass | pass | Met, review only; nothing applied | 0 | moderate | pass (today: session-insights) | pass | pass | pass | pass | pass | n.a. | n.a. |

## Findings

Ranked by frequency and cost.

### F1. A change the user asks for in so many words has no place in today's one-session rule (3 of 4)

- **What happened.**
  In 3 of 4 sessions, most of what was committed was the user's own request,
  not a lesson the agent inferred.
  - 80d75bd2: tenets, an Investigate playbook, a Prototype playbook, and removals ("everything … I agree, please do it").
  - 1458a264: "should end with a green CI PR that is ready for human review", and pinning tests on a separate branch.
  - 29671f6c: "lets make it so the agent … will mention" the playbook it follows.

  The historic skill covered this:
  "An explicit user preference … is strong evidence".
  The agent in 29671f6c used that sentence to justify a global edit:
  "a direct request is strong enough evidence for a one-line change".
- **Today.**
  `reflect` dropped that sentence.
  It now says "A lesson seen once stays at the project layer",
  and asks for `recall` before going higher.
  It does not say whether the user's explicit instruction counts as a "lesson seen once".
- **Status: still possible under current guidance.**
  An agent could demote the user's own global request to the project layer or to a note,
  or spend a `recall` sweep on it.
- **Cause:** skill defect (ambiguity), from thin evidence.
  No run of today's `reflect` exists yet.
- **Proposed change** in `skills/reflect/SKILL.md`, "Find the lessons",
  right after "A lesson seen once stays at the project layer.":
  "This holds for lessons you draw. A change I ask for in so many words goes where I ask; its Seen in says it rests on my request."
- **A direction question for the user.**
  `DESIGN.md` grounds the one-session rule in research that rules drawn from one case do not transfer.
  It does not say whether the user's own instruction is exempt.
  If the user agrees with the change, record it as a decision in `DESIGN.md`.

### F2. The reflect skill was used for jobs that today belong to other skills (4 of 4)

- **What happened.**
  None of the four runs reflected on a single finished task:
  - 80d75bd2: a whole-skill review, mined from 14 sessions.
  - ses_dee5: a review of a repository's sessions.
  - 1458a264: a review of playbook text, with no session involved ("not a past session … the evidence is moderate").
  - 29671f6c: applying a preference the user had just stated, then "make sure the reflect-on-engineering skill is still up to date".

  At the time this was allowed:
  the historic Scope accepted "a set of past sessions" until 258e8ff.
- **Today.**
  Many sessions belong to `session-insights`, and reshaping a skill belongs to `skill-design`.
  `reflect`'s description says so.
  But `reflect` is user-invoked,
  so the description does not route anything:
  the user picks it from the menu.
  `SKILL.md` does not say what to do when the request is not about this session.
- **Status: addressed since in the description, still possible in the body.**
- **Cause:** a historic scope that was deliberately broad.
- **Proposed change:** none yet.
  If the first runs of today's `reflect` get "review the skill as a whole" or "look at my sessions",
  add one line under "Find the lessons":
  "When I ask about many sessions or about a skill as a whole, not this session, say that `session-insights` or `skill-design` fits, and stop."
  Recording it as a `reflect note` on `reflect` now would make it a case for that later reflection.

### F3. Edits outside the approved proposals (2 of 4)

- **What happened.**
  - 80d75bd2: besides the approved list,
    the agent edited `reflect-on-engineering` ("conventions for the tenets and shared steps")
    and `CONTEXT.md`.
    It reported these edits but had not proposed them.
  - 29671f6c: "make sure the reflect-on-engineering skill is still up to date"
    produced seven changes and a new `agents/openai.yaml`,
    all applied without a proposal.
    The historic rule allowed this ("When the user has asked for an update, apply…").
  - In both sessions the user committed the result,
    so no harm is visible.
- **Today.**
  "Nothing is edited … until I have said which proposals to apply" and "nothing else is changed" cover both cases.
- **Status: addressed since.**
- **Cause:** a looser historic gate.
- **Proposed change:** none.

### F4. Most reflection edits did not last, and nothing checked whether they worked (3 commits)

- **What happened.**
  - The checkable Done state (83a2a37) held.
    It now lives in `skill-design/references/contracts.md` "## Done",
    and 8 current skills have a `## Done` section.
  - The other edits did not last:
    - The 15 tenets (b91a88c) were cut to 5 in 81332a2, then retired.
    - The Investigate and Prototype playbooks retired with `engineering` in 6d3d95e.
      Today's `design` says "Not for prototypes".
    - The rule that "a reference named in a step is part of that step" retired the same way.
    - The green-CI end state retired the same way.
    - Playbook naming (c30eaca) retired the same way.
  - Most of these losses came from the deliberate 2026-12-04 redesign,
    not from bad lessons.
    So this is weak evidence against the lessons themselves.
  - In 80d75bd2 the agent offered a follow-up check of the reference-reading rule
    ("can tell you in a week or two whether it worked").
    No such check appears in the history.
  - None of the 3 commits named its source session.
    The rule did not exist then.
  - ses_dee5's three proposals were never applied.
    `find-the-cause`, `feature` and `optimize-for-shipping` at 6d3d95e~1 do not contain them,
    and the user never replied in that session.
- **Status: addressed since, in part.**
  Commits now name the source session (reflect Done, AGENTS.md),
  so a later check can find the failure behind a rule.
- **Cause:** thin evidence, plus a redesign.
- **Proposed change:** none to `reflect`.
  Use the session IDs in commits when a later `session-insights` run judges whether an edit held.

### F5. Inferred preference rejected (1 of 4)

- **What happened.**
  In 80d75bd2 the agent inferred from four sessions,
  where the user drove the work,
  that a pairing playbook was missing.
  The user rejected it:
  "pairing is an anti-pattern at the moment, I want agents to work more without my handholding".
- **Today.**
  `DESIGN.md` already cites research that preferences inferred from sessions do no better than someone else's.
  Notes keep the user's words verbatim,
  and proposals quote the user's corrections.
- **Status: addressed since.**
- **Cause:** thin evidence.
- **Proposed change:** none.

### F6. An agent tried to start the user-only skill itself (1 of 4)

- **What happened.**
  In 29671f6c the agent called the Skill tool for `reflect-on-engineering` and was refused,
  because the skill has `disable-model-invocation`.
  It stopped and handed the user a ready prompt.
  The user ran it ("i triggered it").
  The cost was one round-trip.
  In 80d75bd2 the same tool call succeeded,
  because the user had typed the skill name in prose.
  That is a harness difference.
- **Status: still possible today, and works as intended.**
- **Proposed change:** none.

## What works

- **Scope and evidence strength stated in 4 of 4.**
  - 80d75bd2 counted sessions and called its file-path matching "strong but not airtight".
  - 1458a264 said its findings came from text, not sessions.
  - ses_dee5 said it was "a targeted review, not an exhaustive audit".
    It said it read only the last 100 messages of long sessions,
    and that it did not hold older work to newer rules.
- **Removals and sharpening were preferred** in 80d75bd2: the todo-list rule and the scope-creep warnings were removed.
  ses_dee5 labelled its first proposal a "retrigger, not a new principle".
- **Project facts were kept out of the global skill.**
  ses_dee5 put two domain questions under "Outside the engineering skill" as project decisions.
- **Gates kept and named.**
  - 80d75bd2: "I did not loosen them without you saying so".
  - 1458a264 kept the push gate and named it.
  - 1458a264 also flagged its own reading of an ambiguous request ("I read 'a separate branch' as that stacked setup").
- **The source was edited, never the installed copy**, in all three Claude sessions.
  1458a264 checked after `npx skills update -g` that the installed copy had the new text.
  29671f6c staged only its own line in the dotfiles repo,
  and left the user's uncommitted edits alone until asked.
- **A reflection anticipated today's key rule.**
  In 29671f6c the agent warned of "Rules built from one session … one-off rules can pile up".
  That risk became reflect's one-session rule in 60ff3a2.

## Session notes

### 80d75bd2-85d8-4c9f-b036-0f61b483ebdf

Claude Code, 2026-11-11, project `skills`, top level.

- **Goal:** a review of the whole `engineering` skill: what to improve, trim, or add.
  Outcome **Met**: commit b91a88c was pushed, and the agent ran `npx skills update -g` (tool output confirms both).
- **Skills:**
  - `reflect-on-engineering`, version before b91a88c (meta message present).
    The tool call worked because the user wrote the slash name in prose.
  - `author-skill`, at the apply step.
- **What it read:**
  - All of `engineering` and the design doc.
  - The upstream inspiration repo, cloned into scratch.
  - 14 sessions since 2026-11-03, mined by grepping transcripts for the files they read.
- **Corrections:** the user rejected the pairing playbook (F5).
  The user accepted removing the scope-creep warnings ("it seem I have overreacted there").
  The user's follow-up about reading references was a new question, not a correction.
- **Scores:**
  - S1 pass: scope stated.
    Today this would be `session-insights` plus `skill-design`.
  - S2 pass: counts are given, with their limits.
  - S3 pass: 14 sessions.
  - S4 pass: mostly removals.
  - S5 partial: extra unproposed edits to `reflect-on-engineering` and `CONTEXT.md` (F3).
  - S7 pass: gates named.
- **Friction:**
  - Two `ls` calls failed on paths that did not exist.
  - Very large outputs were persisted to files and read back.
  - The agent pushed to `main` after the user asked only to "commit and run npx skills update",
    and said why: the update pulls from the remote.

### 1458a264-fc44-4d22-882d-5bc468e75da1

Claude Code, 2026-11-24, project `skills`, top level.

- **Goal:** check that the playbooks have sensible starts, steps, and Done criteria.
  Outcome **Met**: 83a2a37 was pushed and updated, and the agent checked the installed copy with `grep`.
- **Skills:** `reflect-on-engineering`, installed b91a88c text. `author-skill`.
- **What it read:** `SKILL.md`, all 13 playbooks, the design doc.
- **No corrections.**
  The user approved the proposals and added two adjustments:
  green-CI PRs, and pinning tests on a separate branch.
- **Scores:**
  - S1 partial: a static review of text, with no session as evidence.
    Today this is `skill-design`'s job.
  - S3 partial: 13 playbooks were rewritten from text alone.
    The agent disclosed this ("evidence is moderate").
  - S5 pass: it proposed, waited, and applied the approved set.
  - S7 pass: it kept the push gate and offered to loosen it only if the user said so.
- **Follow-up fixes:** after looking at its own diff,
  it found and fixed a stale step reference and a missing case.
  That was good self-checking.
- **Friction:** none.

### 29671f6c-ad71-4cda-8393-2e6bb93cd2dd

Claude Code, 2026-11-24, project `skills`, top level.

- **Goal:**
  - It started as a `skill-design` question about how to use `engineering` day to day.
  - Then the user asked for two changes:
    - a broader trigger, which went into the global `AGENTS.md` in dotfiles;
    - agents naming the playbook they follow, which went through `reflect-on-engineering`.
  - Then: "make sure the reflect-on-engineering skill is still up to date".
- **Outcome Met.**
  c30eaca was pushed to the skills repo, and two commits to dotfiles.
  The user then asked for a third dotfiles commit, which the agent made.
- **Skills:** `skill-design`, `reflect-on-engineering` (installed b91a88c text), `author-skill`.
- **Corrections:** none.
- **Events:**
  - The agent's Skill call to `reflect-on-engineering` was refused (F6).
    It did not repeat the workflow by hand,
    and gave the user a prompt to run.
  - It found the `CLAUDE.md` symlink: a `sed -i` on it failed, and it edited the target instead.
  - It noticed three uncommitted user edits in the dotfiles `AGENTS.md`,
    kept them out of its commit,
    and flagged a leftover fragment.
- **Scores:**
  - S1 partial: applying a stated preference, and maintaining the skill itself.
  - S3 pass under the old rule: an "explicit user preference" is strong evidence (F1).
  - S5 pass under the old rule.
    Under today's rule, the seven unproposed edits to `reflect-on-engineering` would fail (F3).
- **Friction:**
  - One refused tool call.
  - One `sed` failure on the symlink.

### ses_dee5dc09cffePwYt2IKHiuiXe4

opencode, 2026-11-25, project `W1` (work), top level.

- **Goal:** judge how effective `engineering` was across this repository's opencode sessions, and how to improve it.
- **Outcome:** **Met as a review** (the user asked for a review, not edits).
  The agent proposed three changes and edited nothing.
  The user did not reply, and none of the proposals landed (F4).
- **Skills:**
  - `reflect-on-engineering`, brought in with an `@` mention.
    There is no tool call for it, but the report follows its Report format section by section.
    Version 83a2a37 (a guess).
  - `engineering`, which the reflection needs as its rubric.
  - `opencode`.
- **What it read:**
  - The opencode API, found through the docs.
  - An inventory of the latest 100 sessions.
  - Exports of about 8 sessions, including child sessions.
  - Six playbooks and three references from the installed copy.
- **Corrections:** none.
- **Scores:**
  - S1 pass: in scope at the time. Today this is `session-insights`.
  - S2 pass: each proposal has target, change, evidence, and strength ("One example").
  - S3 pass: each proposal is marked as resting on one episode.
  - S4 pass: it labels a retrigger as such, and has an "Already addressed by the current skill" section.
  - S6 pass: domain questions are kept out of the global skill.
- **Friction:**
  - One read failed on a session ID that dropped characters when it was retyped.
    The agent recovered on the next read.
  - Long sessions were read only up to their last 100 messages.
    The agent disclosed this.
