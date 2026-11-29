---
name: session-insights
description: User-invoked review of many past agent sessions, from Claude Code or opencode, that ends in a report with recommendations. Use when the user asks for insights from their sessions, to review past sessions or transcripts for a skill or a question, or to find the problems agents keep running into. Not for reflecting on the work of the current session (use reflect-on-engineering), and not for editing a skill (use author-skill).
disable-model-invocation: true
metadata:
  opencode/autoinvoke: false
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

Sessions hold whatever the user worked on,
including things that are private or sensitive.
So nothing is read
before the user has agreed which sessions are in scope.

## Agree the scope first

Before reading any session,
settle these with the user,
and ask about what the request leaves open:

- **Question.**
  What the review should answer,
  such as "how well does `engineering` work",
  and which skills, if any, it targets.
- **Harness.**
  Claude Code, opencode, or both.
- **Source.**
  For opencode,
  which server or servers to read from.
  The user runs several,
  so never assume the default one.
  For Claude Code,
  the projects directory,
  which is usually the default.
- **Time range.**
  Default to the last 30 days.
- **Projects and topics to leave out.**
  Ask about these explicitly.
  Leave out the sessions the user names
  without opening them,
  and skip any session you open
  that turns out to be about a topic they excluded.

State the scope back in one short list
and wait for the user to confirm it.
Never read credential stores,
auth files,
or the credential and account tables of a harness database,
even when they sit next to the sessions.

## Get to the sessions

Work out how to read the harness's sessions
from what is installed,
since where and how they are stored
changes between versions.
Start from the harness itself:
Claude Code keeps transcripts under its config directory,
and an opencode server reports its own data paths
(`opencode debug paths --server <url>`).

- Open session stores read-only.
- Learn the structure before reading content:
  file layout, columns, record types,
  and key names.
- Filter by time, project, and skill
  before reading any text,
  so sessions out of scope never reach you.
- Reduce each session to a compact view
  before analysing it:
  the user's prompts,
  the agent's messages,
  skill loads,
  one line per tool call,
  tool errors,
  and interrupts.
  Raw transcripts are too large to read many of.
  A script in the scratch directory is usually the fastest way.

Leave out this review's own session
and earlier insight sessions.

## Read each session

1. **Triage.**
   List the sessions in scope with their metadata,
   such as skills loaded, prompt count,
   interrupts, and tool errors.
   When there are more than you can read in full,
   read every session that loaded a target skill,
   then a sample of the rest,
   weighted towards sessions with interrupts, errors, or many prompts.
   Say how you sampled.
2. **Note each session**
   in the same shape:
   - session ID, date, project
   - the goal, and how the session ended
     (see below)
   - the skills loaded,
     and the parts of them the agent read
   - each user correction,
     redirect, or interrupt,
     with a short quote and what caused it
   - where the agent followed a skill,
     ignored it,
     or did something the skill does not cover
   - friction with tools, the harness, or permissions,
     such as the same command failing repeatedly
3. **Fan out** when the harness has subagents
   and the scope holds more than about ten sessions.
   Give each subagent a batch of sessions,
   the note shape above,
   and the target skills' current text.
   Have it return notes, never transcripts.

A session rarely says whether it went well,
so judge its ending from what happened:

- **Met.**
  The work reached its end state,
  such as a commit, a PR, or an answer,
  and the user moved on
  or said they were satisfied.
- **Met after correction.**
  It got there,
  but only after the user redirected the agent.
  Count the corrections.
- **Abandoned.**
  The user stopped,
  started over in a new session,
  or did the work themselves.
- **Unclear.**
  Say so rather than guessing.

## Use the skills' history

The user changes their skills often
to see whether the changes work,
so the sessions span several versions of each target skill.
Find each target skill's change history
in its source repository
(such as `~/workspaces/personal/skills`,
with `git log` on the skill's files),
and place every session on it by date.
This does two things.

**Evaluate recent changes.**
For each change to a target skill in the time range,
read what it meant to fix
from its commit message and diff.
Compare the sessions before it with those after it
on that behavior:
did the problem stop,
and did a new one start?
With only a few sessions on one side,
say the evidence is thin.

**Sort findings by version.**

- **Current.**
  The problem appears in sessions after the last change
  to the rule involved,
  or the current text still allows it.
  Only these become recommendations.
- **Fixed since.**
  Every session that shows it predates a change
  that addresses it.
  Report it briefly.

## What to look for

For each target skill:

- **Routing.**
  Did it load in the sessions where it should have,
  and not in the ones where it should not?
  A missed load points at its description,
  or at the `AGENTS.md` line that points to it.
  Inside the skill:
  did the agent reach the right part,
  such as the right playbook or reference?
- **Rules that changed the outcome.**
  Which rules changed a decision for the better,
  and which were read but changed nothing.
- **Corrections.**
  Every time the user corrected the agent
  while the skill was loaded.
  Would a rule have prevented it,
  or did a rule cause it?
  These are the strongest evidence.
- **Skipped steps and misfires.**
  Steps the agent skipped, and why;
  rules that were ambiguous,
  conflicted with another rule or the codebase,
  or pushed towards a worse result.
- **Flags.**
  Problems with a rule
  that the agent itself raised.
  Verify each before reporting it.

For the `engineering` skill,
judge with the criteria in `../reflect-on-engineering/SKILL.md`
under "Gather evidence" and "Judge each finding".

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

## Judge each finding

- **Strength.**
  Count the sessions that show it.
  One session is weak evidence;
  several sessions,
  or an explicit statement from the user,
  are strong.
  Say which.
- **Target.**
  Name where the fix belongs:
  a file in a skill,
  a skill's description,
  a global or project `AGENTS.md`,
  a new skill or script,
  harness settings,
  or how the user prompts.
- **Shape.**
  Prefer sharpening or removing a rule
  to adding one.
  A rule that never changes a decision
  is a candidate for removal.

"No changes needed" is a valid result for a skill.
Do not invent findings to fill the report.

## Report

Write the report to a file outside any repository:
the path the user gives,
or else the task folder or scratch directory.
It holds:

1. **Scope.**
   The question, harness, sources, time range,
   what was left out,
   and how many sessions were read and how they were sampled.
2. **At a glance.**
   A few lines:
   the kinds of work,
   how sessions ended (met, met after correction, abandoned),
   and the biggest finding.
3. **Recent changes.**
   For each change to a target skill in the time range:
   what it meant to fix,
   whether the sessions after it show the fix working,
   and any new problem it introduced.
4. **Per target skill.**
   What works,
   with evidence;
   problems, ranked by how often and how costly they were,
   each with session IDs and dates;
   and the proposed change for each,
   with its target file and the wording or a precise summary of it.
5. **Across all sessions.**
   Recurring problems that are not about a target skill,
   in the same shape.
6. **How the user prompts.**
   Patterns the user could change,
   if any.
7. **Fixed since.**
   Problems that the current skill text already addresses.

Quote the user only as much as a finding needs.
Leave out secrets, credentials,
customer names, and other personal details.
The final reply gives the report's path
and the three findings that matter most.
Do not edit any skill:
when the user wants a change applied,
it goes through `author-skill`,
and for `engineering`, through `reflect-on-engineering`.
