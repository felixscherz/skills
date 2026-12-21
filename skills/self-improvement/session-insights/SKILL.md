---
name: session-insights
description: User-invoked review of many past agent sessions, from Claude Code or opencode, that ends in a report with recommendations. Use when the user asks for insights from their sessions, to review past sessions or transcripts for a skill or a question, or to find the problems agents keep running into. Not for the current session (reflect), and not for editing a skill.
disable-model-invocation: true
metadata:
  opencode/autoinvoke: false
  depends-on: recall
---

# Session insights

The user changes their skills often
and wants to know how the changes hold up in real work.
This skill reads many past sessions,
finds what works and what agents keep running into,
and writes a report with recommendations.
It answers a question the user gives,
usually how one or more skills hold up,
and also reports any problem that keeps showing up,
whether or not it touches those skills.

## Agree the scope first

Sessions hold whatever the user worked on,
including private work,
so no session content is read
before the user has confirmed the scope.
Propose it in one short list,
filling in what the request leaves open with these defaults,
and wait for the user's confirmation or changes:

- **Question**: what the review should answer,
  and which skills it targets.
- **Harness and source**: the current harness,
  and for opencode the server running this session.
- **Time range**: the last 30 days,
  as explicit dates in the machine's time zone.
- **Projects**: every project,
  top-level sessions and their subagents.
- **Left out**: ask what to leave out,
  projects or topics.
  Skip a named session without opening it,
  and drop any session that turns out to be on an excluded topic.
- **Depth**: a sample read in depth,
  or every eligible session, with subagents.
  Say what each costs in coverage and time.
- **Output**: the report's path.
  Scratch extracts go in the session's scratch directory
  unless the user says otherwise.

Never read credential stores, auth files,
or account tables of a harness database,
even when they sit next to the sessions.

## Get to the sessions

Find, list, and read the sessions
as the `recall` skill's `references/sessions.md` describes.
When the store differs from what it says,
inspect it and adapt,
and say that the reference is out of date.

- Open session stores read-only.
- Filter on metadata first:
  time, directory, session relationship,
  and the exclusions.
- Reduce each session to a compact view
  before analysing it:
  the user's prompts,
  the agent's messages,
  skill loads,
  one line per tool call,
  tool errors,
  and interrupts,
  with enough tool output to reconstruct decisions and outcomes.
  Give subagents these views or scoped read-only access,
  not raw transcripts.

Leave out this review's own session
and earlier insight sessions.

## Read each session

1. **Triage.**
   List the eligible sessions with their metadata,
   such as skills loaded, prompt count,
   interrupts, and tool errors,
   and select by the agreed depth.
   Record the eligible count, the sample size,
   and how sessions were selected.
   A sample weighted towards interrupts or errors
   finds friction
   but cannot say how often it occurs.
   Before a full-depth review,
   show the user the eligible count and a plan:
   batch size, concurrency,
   and an estimate of time and cost,
   with a small pilot offered to sharpen it.
   Wait for approval of the run and its limit;
   delegation does not supply that approval.
2. **Track coverage.**
   For a full-depth review,
   assign bounded batches of session IDs,
   and keep a ledger of excluded, assigned,
   partially reviewed, and reviewed IDs.
   A session counts as reviewed only when it has the note below;
   an inventory or a summary of its last message is not that note.
   Reassign incomplete work in smaller batches.
   Before calling the review complete,
   reconcile every eligible ID.
   When the limit is reached or something blocks,
   report the completed and outstanding counts and why,
   and ask before extending the limit
   or falling back to a sample.
3. **Note each session**
   in the same shape:
   - session ID, date, project
   - the goal, and how the session ended
     (see below)
   - the skills loaded and their recorded version,
     and the references read
   - each user correction,
     redirect, or interrupt,
     with a short quote and what caused it
   - where the agent followed a skill,
     ignored it,
     or did something the skill does not cover
   - friction with tools, the harness, or permissions,
     such as the same command failing repeatedly
4. **Fan out** when the user chose a full-depth review.
   Give each subagent a bounded batch,
   the scope and exclusions,
   the note shape above,
   and the skill text the sessions loaded,
   not only today's.
   Have it return redacted notes with evidence,
   and its completed, partial, and outstanding IDs.
   Check the evidence behind findings you report.

Judge each session's ending from what happened:

- **Met.**
  The work reached its end state,
  such as a commit, a PR, or an answer,
  and the user moved on
  or said they were satisfied.
- **Met after correction.**
  It got there,
  but only after the user redirected the agent.
  Count the corrections.
- **Partial or blocked.**
  The record shows an unmet part,
  a pending decision, or a permission or tool blocker.
- **Abandoned.**
  The record shows the work was dropped,
  or the user says they took it over.
  A session ending is not proof of abandonment.
- **Unclear.**

## Use the skills' history

The sessions span several versions of each target skill.
Judge each session against the skill text it loaded,
taken from the session itself where it is recorded,
and from the skill's history in its source repository otherwise.
When the loaded version cannot be established,
say so.

For each finding,
say whether the current text still has the weakness,
or already addresses it.
Recent changes get their own look:
what each meant to fix,
from its commit message and diff,
and what the sessions since show.
A problem counts as fixed in practice
only when later sessions show it.

## What to look for

For each target skill:

- **Routing.**
  Did it load in the sessions where it should have,
  and not in the ones where it should not?
  A missed load points at its description,
  or at the `AGENTS.md` line that points to it.
  Inside the skill:
  did the agent reach the right part?
- **Rules that changed the outcome**,
  and rules that were read but changed nothing.
- **Corrections** while the skill was loaded:
  would a rule have prevented it,
  or did a rule cause it?
  A new requirement or a change of direction is not a correction.
- **Skipped steps and misfires**:
  steps the agent skipped, and why;
  rules that were ambiguous,
  conflicted with another rule or the codebase,
  or pushed towards a worse result.
- **Flags**: problems with a rule
  that the agent itself raised.

Across all sessions,
whatever the target:

- the same kind of correction in several sessions
- the user repeating the same instruction or preference,
  which belongs in a skill or an `AGENTS.md`
- the same tool error or harness friction,
  such as permission prompts or a command
  that fails the same way each time
- agents overstepping the scope,
  asking more questions than needed,
  stopping short,
  or looping
- work that a missing skill or script would have made easier
- waits the user always approved without changing anything,
  each with how often it came up:
  a gate that never changes the outcome
  costs attention and guards nothing,
  so it is a candidate to make conditional or remove

## Judge each finding

- **Strength.**
  Count the distinct reviewed sessions that show it,
  with the denominator and how they were sampled.
  One session is an example, not a pattern.
- **Cause.**
  Tell a skill defect from noncompliance,
  a conflicting instruction, a permission boundary,
  or thin evidence.
- **Target.**
  Where the fix belongs:
  a file in a skill,
  a skill's description,
  a global or project `AGENTS.md`,
  a new skill or script,
  harness settings,
  or how the user prompts.
- **Shape.**
  Prefer sharpening or removing a rule
  to adding one.

"No changes needed" is a valid result for a skill.
Do not invent findings to fill the report.

## Report

Write the report to the agreed path.
Keep session IDs as evidence;
leave out secrets, customer names, private URLs,
and quotes beyond what a finding needs.
It holds:

1. **Scope.**
   The question, harness, sources,
   time range and time zone,
   what was left out,
   the depth and how sessions were sampled,
   and the counts of eligible sessions
   and sessions reviewed in depth.
2. **At a glance.**
   The kinds of work,
   how reviewed sessions ended,
   and the biggest finding.
3. **Recent changes.**
   What each meant to fix,
   what later sessions show,
   and what remains unknown.
4. **Per target skill.**
   What works, with evidence;
   problems, ranked by frequency and cost,
   each with session IDs and counts with their denominator;
   and the proposed change for each,
   with its target file and the wording,
   and whether the current text already addresses it.
5. **Across all sessions.**
   Recurring problems that are not about a target skill,
   in the same shape.
6. **How the user prompts.**
   Patterns the user could change,
   if any.
7. **Sessions reviewed.**
   For each session read in depth:
   its goal, outcome, relevant corrections,
   and assessment.

The final reply gives the report's path,
the three findings that matter most,
and any limit on coverage,
such as a sample standing in for the whole.
Do not edit any skill:
when the user wants a change applied,
it is made in the skill's source,
never in an installed copy.
