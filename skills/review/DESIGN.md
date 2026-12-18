# Design: review

## The idea

A review that does not know what the change was meant to do
can only check that the code looks reasonable.
So a review starts by stating the intent in its own words,
for the author to confirm or correct,
and judges the change against it.

The blockers it names on its own,
beyond bugs and missed intent,
are the quiet ways a change goes wrong
when agents write much of the code:
a name that does not say what the thing is,
an existing test bent to make the build pass,
and a check removed or weakened without a reason.
Each looks harmless in a diff
and costs a lot later.

Acting on a review is the other half of the same job:
feedback is a claim about the code to check,
not an instruction to follow.

## What it leaves out

- **How to find bugs.**
  Security checklists, style rules,
  and review heuristics in general are craft
  (`../skill-design/references/durability.md`).
- **How the change should have been tested.**
  Asking for it tended to restate what CI already shows
  (`ea2931b`).
- **How to open a PR or MR and write its description** (2026-12-11).
  `engineering` had a playbook for it,
  used in 14 sessions,
  and it went when `engineering` was split.
  The 2026-12-10 session review asked whether to bring it back here.
  I chose not to:
  what a good PR or MR looks like depends on the project,
  its forge, templates, and team habits,
  so it belongs in that project's `AGENTS.md` or docs,
  not in a global skill.
  The prose in it is still covered by `unslop`.

## Decisions

- **Reviewing and acting on reviews are one skill**
  (`ea543b8`),
  taken out of `engineering`'s review-code and address-feedback playbooks
  and their references.
  Both turn on the same thing:
  what counts as a blocker.
- **The review has a fixed shape**,
  with "None" under Blockers rather than no section,
  so I can read every review the same way
  and see at a glance that nothing blocks.
- **A missing intent is inferred, not asked for** (2026-12-18).
  The review used to stop and ask me when the motivation was unclear,
  while its template already marked an intent as inferred.
  The author confirms or corrects the stated intent anyway,
  so the stop added a round-trip that guarded nothing.
- **Nothing is posted and no code changes during a review.**
  Posting speaks for me.
- **Bots and reviewer agents may be dismissed by the agent;
  a person's comment may not.**
  Dismissing a person is a conversation I own.
- **Fixes go into the commit that owns the code**,
  not on top,
  so the history reads as the change that was meant.
- **A re-review covers only what changed, by range-diff** (2026-12-08).
  Developers skim a second round
  (arXiv:2606.05391),
  so it is kept to what the fixes touched.
- **Evidence quoted in feedback is part of the claim** (2026-12-08).
  Text that claimed approval or quoted a log
  talked supervisors into widening scope 28 to 85% of the time
  (arXiv:2610.27574).
- **No line for "intent no check covers"** (2026-12-08).
  The 2026-12-08 follow-up suggested one;
  I kept the decision above against restating what CI shows,
  since the evidence-of-done line asked of every final reply already covers it.
