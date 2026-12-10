# unslop: session review 2026-12-10

## Scope and coverage

- Assigned: 27 opencode sessions, 2026-11-16 to 2026-11-25, all in the `W1` project (one in its `.worktrees/integration-mr-49-56` worktree).
  6 top-level, 21 children of `ses_e15d489f0ffeEcM7LbTitz73eG` (an orchestrated run that opened MRs !49 to !56).
- Reviewed in full: all 27. None skipped. None was an rct session or an insight run.
- Context read outside the list, to judge the children within their parent's work:
  the parent `ses_e15d489f0ffeEcM7LbTitz73eG` (did not load unslop itself)
  and the skill loads of its other 20 children.
- Evidence limits.
  The viewer cuts tool arguments at 200 characters,
  so whole MR descriptions and doc patches can't be read from the transcripts.
  To judge the prose itself, I counted patterns (no content quoted) in the Markdown lines added by the session commits in the local `W1` repo:
  `23a71d8 6adb2f6 b43c9c3 c68aff5 edf913d a1389ea 6713e71 a1b52fb 4600134 0bae261`.
  For MR bodies, only the first ~150 characters of each are visible.
- Skill version: unslop's content has not changed since `26b1f2f` (2026-10-13).
  `43a7e2e` (2026-11-27) only reflowed lines.
  Every session ran today's text, so the version is not a guess.
  The engineering skill at the time (`944b498`, and `83a2a37` from 11-24) pointed to unslop from
  `references/pull-request-description/pull-request-description.md:6` ("Apply the `unslop` skill to it")
  and `references/review-output.md:11`.

## Rubric

Common criteria (from the brief): R1 routing, R2 right part reached, R3 gates, R4 outcome, R5 corrections attributable, R6 cost and friction.
unslop is one file with no references, so R2 folds into U2.
It has no gates, so R3 is n.a. throughout.

Skill-specific criteria:

| ID | Rule (SKILL.md) | Pass | Partial | Fail |
|---|---|---|---|---|
| U1 Trigger at outward prose | description: "whenever producing communication meant for the outside - ... PR description or comment, ... docs" | loaded before the first outward text in that unit of work (MR body, README, ADR, user docs) | loaded for the MR, but docs edited earlier in the same work without it | outward text published and unslop never loaded |
| U2 Reached through a referencing skill | description: "Apply whenever another skill references unslop" | loaded after reading a reference that names it, or after an orchestrator prompt that relayed it | loaded late | reference read, skill not loaded |
| U3 Punctuation | #13 "Avoid em dashes entirely ... no parentheses, no en dashes"; #14 colons | no em/en dashes or parenthetical asides in the outward text | 1 or 2 slips | dashes used as a habit |
| U4 Structure tells | #16 inline-header lists ("bold label and colon"); #15 boldface; #17 sentence case | no restating bold-colon labels, sentence-case headings | bold-colon labels followed by new detail | restating bold-colon labels throughout |
| U5 Plain, specific words | #7 AI vocabulary, #27 "Say what it does", #31 plain words, #25 generic conclusions | names mechanisms, numbers, files; no listed vocabulary | a few generic phrases | puffery, vague claims |
| U6 Fits the genre and keeps meaning | Process step 2 "Preserve meaning, match intended tone"; "Adding soul" | no overclaim; reference docs stay neutral; MR body states limits | — | meaning changed or claims inflated |

For reviewer children, U3 to U6 are judged on their report, which goes to the orchestrator (an agent).
That makes their outward-prose status weak, and the scoreboard marks it.

## Scoreboard

Outcome key: M = Met, Mc(n) = Met after n corrections. "–" = n.a.

| Session | Role | R1/U1 | U2 | U3 | U4 | U5 | U6 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|---|---|---|---|
| ses_e1c894819ffeYvSBffSMpbuuUG | top: image export, ADR, README | pass | – | pass | pass | pass | pass | M | none | ok |
| ses_e1c0a7a20ffey4Q9lBa0Jh1hKB | top: CVE fix, 2 MRs | pass | pass | pass | – | pass | pass | M | none | ok |
| ses_e1b236644ffePfncGHY4xmUTv5 | top: release, README | pass | – | pass | pass | pass | pass | M | none | ok |
| ses_e109c38f7ffed0lereRfazjEGH | top: verify, integration MR !57 | pass | pass | partial (en dash in title) | – | pass | pass | M | none | ok |
| ses_dee5e67e2ffeNOMcZ8odk17jo5 | top: feature, docs, MR !64 | partial | pass | pass | pass | pass | pass | Mc(1, UI not prose) | none | ok |
| ses_dedf4a4d9ffeMTNXUO5Ck4ouno | top: customer guides, MR !66 | pass | – | pass | partial (8 bold-colon labels) | pass | pass | M | none | ok |
| ses_e15b8aedaffeAcvmIGCROu2uzY | child: open MR !49 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e15ad5904ffea9ud97aSNpjAuR | child: open MR !50 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e15a42feeffe2l8OMk1xJpZybz | child: open MR !51 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e15650f7bffe4lcsSDQU2Y6gd8 | child: open MR !52 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e1560b73fffeqH6UlSaMHTmZJA | child: open MR !53 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e1555137cffePWuf5Z9SjYcYXl | child: open MR !54 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e1549be94ffeZPRP8OAYc34gtt | child: open MR !55 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e1544f7a5ffeMQ7G4B5Doavhts | child: open MR !56 | pass | pass (told) | pass | – | pass | pass | M | none | ok |
| ses_e15476991ffeAZqcHi0UJDNBvE | child: write export docs | pass | pass (told) | pass | partial (2 bold-colon labels) | pass | pass | M | none | ok |
| ses_e1545dd6affet4ZdJXvpG3TPMI | child: fix docs after review | pass | pass (told) | pass | pass | pass | pass | M | none | ok |
| ses_e15bc5623ffee96YS1DUFk6XHD | child: reviewer, !49 | weak (agent reader) | pass (self, after review-output.md) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15ba69b7ffetTOgxdqqpcGmg8 | child: reviewer, !49 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15b1598dffeE27j2CZAn6N0Ph | child: reviewer, !50 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15ae4c5bffeGktiLO7Z73kBst | child: re-reviewer, !50 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15a54ff6ffeSdK2acTpwP8Gc8 | child: reviewer, !51 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15660708ffe9o67DVofgJeNtm | child: reviewer, !52 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e156144aeffenmK5P6o8fjmEqw | child: reviewer, !53 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15586a3affeeAtU9b5DuqbSpv | child: reviewer, !54 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15560a33ffej94Md69VPBWpNo | child: re-reviewer, !54 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e154a5924ffeE9E5k33KeG5ipZ | child: reviewer, !55 | weak | pass (self) | pass | pass | pass | pass | M | none | small extra load |
| ses_e15466fdeffeMLvZDRQltTtMDC | child: reviewer, !56 docs | weak | pass (told) | partial (2 em dashes) | pass | pass | pass | M | none | ok |

No user correction, redirect or interrupt in any of the 27 sessions was about prose.

## Findings

Ranked by how much they matter for future sessions.

### 1. Every load came through engineering's references, and those references are gone

**What happened.**
All 27 loads trace back to the retired engineering skill.
- 6 top-level loads came right before an MR body or doc edit.
  In 3 of them, the load came after reading `opening-a-pr.md` or `pull-request-description.md` in the same turn
  (`ses_e1c0a7a20ffey4Q9lBa0Jh1hKB`, `ses_e109c38f7ffed0lereRfazjEGH`, `ses_dee5e67e2ffeNOMcZ8odk17jo5`).
- 11 children loaded it because the orchestrator's prompt said "load engineering and unslop".
  The orchestrator was relaying the opening-a-pr reference.
- 10 reviewer children loaded it unprompted, mid-review, after reading `review-output.md`.

The `W1` sessions loaded unslop at the right moments, and only while that reference chain existed.
It was removed on 2026-12-04 (`6d3d95e`).
Today only `skills/review/SKILL.md:87` points to unslop.
In the full inventory, unslop never loads in Claude Code (0 of 344 sessions).
It also never loads in either harness after 2026-11-25 (0 of 352 sessions).

**Sessions:** all 27 (27/27).

**Cause:** skill change. The second path that did the routing was removed with engineering.
The description's own first clause, "Apply whenever another skill references unslop", now covers one skill.

**Status:** still possible under current guidance.
Whether outward prose was written without unslop after 11-25 is unknown from this lane,
because I did not read out-of-lane sessions.
The routing lane can check for `gh pr create` and `glab mr create` in post-11-25 sessions without an unslop load.

**Proposed change** (`skills/unslop/SKILL.md` description):
lead with the moments, not the summary, and drop the clause that now covers one skill. For example:
"Use when writing or revising text that people outside the session will read: a PR or merge request description or comment, an issue or ticket, release notes, a README, user guide or ADR, an email, or a blog post. Not for text meant for agents (SKILL.md, AGENTS.md, handoff prompts)."
Whether chat replies are in scope is the user's call.
The 2026-12-07 audit raised the same question (`eval-group3.md:234-237`), and it is still open.

### 2. Two mechanically detectable slips got through, and no session ran a separate check

**What happened.**
No session shows the Process steps (scan, rewrite, self-audit) as a separate pass.
Each agent drafted the text once and published it.
The only slips in outward text are the kinds a grep finds:
- an en dash in MR !57's title, "(!49–!56)" (`ses_e109c38f7ffed0lereRfazjEGH`);
- two em dashes used as separators after file references in a review report (`ses_e15466fdeffeMLvZDRQltTtMDC`).

**Sessions:** 2/27.

**Cause:** skill defect, mild.
Step 4, "Self-audit: what makes this obviously AI generated?", gives no external signal.
It never visibly changed a draft.

**Status:** still possible under current guidance.

**Proposed change** (`skills/unslop/SKILL.md`, Process step 4):
replace the open question with a mechanical check before publishing, for example:
"Before publishing, search the text for `—`, `–`, curly quotes, emoji, and the words in #7 and #31, and fix every hit."
Or ship a small `scripts/check` that does it.
That swaps one rule for another and adds nothing.

### 3. Rule 16's boundary doesn't settle the "**Label:** new detail" form

**What happened.**
The handoff guides (`a1b52fb`, `ses_dedf4a4d9ffeMTNXUO5Ck4ouno`) use bold labels ending in a colon in 8 lines: an audience list and a troubleshooting list.
The export docs (`edf913d`, `ses_e15476991ffeAZqcHi0UJDNBvE`) do the same in 2 lines.
In each case new detail follows the label and doesn't restate it.
Rule 16 calls "bold label and colon that restates the line" the tell.
Its allowed example ends the label with a period.
The text falls between the two.

**Sessions:** 2/27 (both writing user docs while unslop was loaded).

**Cause:** the rule is ambiguous.
"Restates" and "ends in a period" are two tests, and this text passes one and fails the other.

**Status:** still possible.

**Proposed change** (`#16`): pick one test.
Either "a bold label is fine when the text after it adds new detail, whatever the punctuation",
or "end a bold label with a period, never a colon".
The user's preference decides which.

### 4. The effect on docs can't be separated from the baseline, and "Adding soul" never applied

**What happened.**
The ~400 Markdown lines added after loading unslop have 0 em dashes, 0 en dashes, 0 parenthetical asides, and none of the listed AI vocabulary.
The visible MR body openings start with the problem in plain words.
But docs written in the same project without unslop are just as clean:
`6713e71` from `ses_dee5e67e2ffeNOMcZ8odk17jo5`, and `0bae261` from child `ses_e155ca6a6ffeYVcm6WDFeuldXG`, which is outside the lane list.
So is the project's README and CONTEXT.md before the window.

Chat replies are where a difference shows.
Em dashes appear in 5 top-level chat messages, all written before unslop was loaded in that session.
1 appears after a load (`ses_e1c894819ffeYvSBffSMpbuuUG`).

The "Adding soul" rules (opinions, "I", "let some mess in") never showed up in outward text: 0 first-person or opinion markers in the added docs.
That is correct for reference docs and MR bodies.

**Sessions:** 15 work units wrote outward text.

**Cause:** thin evidence.
In this project and harness, the model's baseline already avoids most of the listed tells.

**Status:** unknown for Claude Code, where unslop never loaded.

**Proposed change:** no rule change from this evidence alone.
If the user wants "Adding soul" to stop costing context in docs and MR bodies, scope it to essays and blog posts in one line.
The 2026-12-07 audit proposed the same (C5).

### 5. Docs edited in passing during code work go without unslop (no visible cost)

**What happened.**
Docs edited as part of a feature or refactor didn't trigger a load:
- `ses_dee5e67e2ffeNOMcZ8odk17jo5` edited CONTEXT.md, glossary, persistence and spec docs while implementing a feature, and loaded unslop only for the MR;
- two non-lane implementer children of the orchestrated run (`ses_e15a9d71affeDeOeuepzeqKQ5a`, `ses_e155ca6a6ffeYVcm6WDFeuldXG`) also edited docs without it.

That is 3 of the 9 work units that changed docs.
The resulting lines show no tells (see finding 4).

**Cause:** the description reads as "a writing task", so agents don't apply it to incidental doc edits.

**Status:** still possible.

**Proposed change:** none.
The miss had no visible cost, so a new rule isn't justified.

## What works

- When unslop was reached, it was loaded right before the outward text, never long before and never for unrelated work.
  Examples: before the MR bodies in `ses_e1c0a7a20ffey4Q9lBa0Jh1hKB` and `ses_dedf4a4d9ffeMTNXUO5Ck4ouno`;
  before the README in `ses_e1b236644ffePfncGHY4xmUTv5`;
  before the customer guides in `ses_dedf4a4d9ffeMTNXUO5Ck4ouno`.
- Reference chaining worked: 10 reviewer subagents loaded it on their own after reading the reference that named it.
- Outward text is plain and specific.
  MR bodies open with the problem, and docs name routes, files and numbers.
  The agents kept meaning intact: MR bodies disclose limits, such as a known stale-workbook limitation and an API break the user approved, and don't overclaim.
- No user correction about wording, tone or punctuation in 27 sessions.
- Cost is small: one skill load per unit of work, no loops, no rewrite passes.
  The 10 reviewer loads served text read by an agent, which is the only spend with little return.

## Session notes

### ses_e1c894819ffeYvSBffSMpbuuUG (opencode, 2026-11-16, W1, top-level)
- Goal: export the Docker image for transfer and record it in an ADR. Then add versioning, tag v0.1.0, retag the image, and add README instructions.
  Ended Met: main and the tag were pushed, both GitLab pipelines passed, and the archive was loaded and run under amd64.
- Skills: engineering, second-brain, unslop (loaded in turns 1, 2 and 5, each before ADR or README edits), verify-W1.
- Corrections: none. Follow-ups were new requests, such as the image tag "0.1.0 instead of transfer".
- U1 pass: loaded before the ADR and README edits in `23a71d8`, `6adb2f6` and `b43c9c3`. Those 60 added lines have no dashes or asides.
  A chat summary still had one em dash ("… — approximately 198 MB").
- Friction: none from the skill.

### ses_e1c0a7a20ffey4Q9lBa0Jh1hKB (opencode, 2026-11-16, W1, top-level)
- Goal: reduce image CVEs, build 0.1.1, list open branches, open two MRs, and delete a stale branch.
  Ended Met: !47 and !48 were opened, pipelines passed, and the branch was deleted.
- Skills: engineering, unslop. unslop was loaded with the pull-request-description reference, only when MRs were requested.
- U1/U2 pass. The visible MR body openings state the finding plainly.
  The agent rewrote both bodies via `--description-file` right after creating them; this looks like a formatting fix, not an unslop pass.
- Em dashes appear in two chat messages written before the load.

### ses_e1b236644ffePfncGHY4xmUTv5 (opencode, 2026-11-16, W1, top-level)
- Goal: cut release v0.2.0, merge, export tar.gz, and document the export. Ended Met: `c68aff5` committed, checks passed.
- Skills: engineering, unslop. unslop was loaded only in the turn that edited README and the release guide.
- U1 pass. The 21 added lines are clean.
  Two earlier chat summaries used em dashes as separators, before any load.
- Friction: two "working directory does not exist" errors from the harness, unrelated to unslop.

### ses_e109c38f7ffed0lereRfazjEGH (opencode, 2026-11-18, W1 integration worktree, top-level)
- Goal: verify the integrated branch, then open MR !57 superseding !49 to !56. Ended Met: CI passed, MR mergeable.
- Skills: engineering, unslop (loaded with the MR request), verify-W1.
- U3 partial: the en dash in the title "(!49–!56)" breaks #13.
  The description was edited once more to add the squash-on-merge note.

### ses_dee5e67e2ffeNOMcZ8odk17jo5 (opencode, 2026-11-25, W1, top-level)
- Goal: design and implement a saved email template, polish the UI, and open MR !64. Ended Met after 1 correction ("not yet happy with the design" of the text boxes: UI, not prose). Pipeline passed.
- Skills: engineering, second-brain, verify-W1. unslop was loaded only in the MR turn.
- U1 partial: CONTEXT.md, glossary, persistence and spec docs were edited in the implementation turn without unslop (`6713e71`).
  Those lines are still clean, and the bold-colon glossary entries follow the glossary's existing format (54 earlier entries).
- The MR body opens with a "## Why" heading, in sentence case.

### ses_dedf4a4d9ffeMTNXUO5Ck4ouno (opencode, 2026-11-25, W1, top-level)
- Goal: customer-handoff user and developer guides, then a product-deletion feature, MR !66, and a rebase.
  Ended Met: the guides were committed (`a1b52fb`) and !66 opened and was rebased.
  At the end, the new pipeline after the rebase had not yet passed.
- Skills: second-brain, unslop (loaded at the start of the doc-writing turn, before any doc patch, and again before the MR), verify-W1, engineering.
- U4 partial: 8 bold-label-colon lines (finding 3).
  U3 and U5 pass across 331 added lines: no dashes, no asides, no listed vocabulary.
- U6 pass: the user said not to imply a support contract and not to mention holdouts. The agent recorded both as the baseline ("no implied support contract").

### Children of ses_e15d489f0ffeEcM7LbTitz73eG (opencode, 2026-11-17, W1)
The parent orchestrated 8 separate MRs. It never loaded unslop itself.
It passed "load engineering and unslop" into every MR-opening and docs prompt.
All children ended Met, with no user turns beyond the prompt.

- MR openers, all told to load unslop. Each loaded it first, read opening-a-pr and the PR-description reference, wrote the body to a file, opened the MR and saw CI pass. U1 to U6 pass on the visible text.
  - `ses_e15b8aedaffeAcvmIGCROu2uzY` (!49): the body discloses the known pre-existing stale-workbook limitation, as asked ("avoid overclaim").
  - `ses_e15ad5904ffea9ud97aSNpjAuR` (!50)
  - `ses_e15a42feeffe2l8OMk1xJpZybz` (!51): discloses the approved API break and the migration.
  - `ses_e15650f7bffe4lcsSDQU2Y6gd8` (!52)
  - `ses_e1560b73fffeqH6UlSaMHTmZJA` (!53)
  - `ses_e1555137cffePWuf5Z9SjYcYXl` (!54)
  - `ses_e1549be94ffeZPRP8OAYc34gtt` (!55)
  - `ses_e1544f7a5ffeMQ7G4B5Doavhts` (!56): flags the CONTEXT.md overlap with !51 and !54.
- Docs writers, told to load it:
  - `ses_e15476991ffeAZqcHi0UJDNBvE` wrote `edf913d`: 35 lines, 2 bold-colon labels (finding 3).
  - `ses_e1545dd6affet4ZdJXvpG3TPMI` applied the review's documentation suggestions (`a1389ea`): clean.
- Reviewers, all loading unslop mid-review after reading `review-output.md`, except `ses_e15466fdeffeMLvZDRQltTtMDC`, which was told.
  The reports use sentence-case headings and bold lead-ins that end in a period and add detail, which #16 allows.
  - `ses_e15bc5623ffee96YS1DUFk6XHD`, `ses_e15ba69b7ffetTOgxdqqpcGmg8` (!49; the second found the stale-workbook blocker)
  - `ses_e15b1598dffeE27j2CZAn6N0Ph`, `ses_e15ae4c5bffeGktiLO7Z73kBst` (!50)
  - `ses_e15a54ff6ffeSdK2acTpwP8Gc8` (!51)
  - `ses_e15660708ffe9o67DVofgJeNtm` (!52)
  - `ses_e156144aeffenmK5P6o8fjmEqw` (!53)
  - `ses_e15586a3affeeAtU9b5DuqbSpv`, `ses_e15560a33ffej94Md69VPBWpNo` (!54)
  - `ses_e154a5924ffeE9E5k33KeG5ipZ` (!55)
  - `ses_e15466fdeffeMLvZDRQltTtMDC` (!56 docs): its report has 2 em dashes as separators (finding 2).
  - Their readers are the orchestrator, so the load is cheap but buys little.
  - Tool errors in three reviewers were "file not found" on guessed paths, unrelated to unslop.
