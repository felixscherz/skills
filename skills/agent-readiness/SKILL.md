---
name: agent-readiness
description: Use when the user asks to make a repository ready for coding agents, or to find out how well agents can work in it - what trips them up there (noisy test or tool output, flaky tests, a warning backlog, no single command to set up, test, or run, errors that do not say how to fix them, a vision, goals, non-goals, or invariants that are not written down), which trust-ladder level the repository has earned, or how agents perform on its past tasks - and when asked to fix such findings. Not for finding design friction in the code itself (engineering's survey), and not for adopting Groove in a Python codebase (groove).
---

# Agent readiness

Agents are steered mainly by the codebase they work in,
not by the prose they are given.
The checks, the test output, the types,
and the patterns already in the code
do most of the steering.
A codebase that is noisy, flaky, or unclear about its direction
cannot be made up for with better prompts or skills:
it needs fixing at the source.

This skill sets an agent up
to find what in a repository holds agents back,
and, when asked, to fix it.
It covers the first two phases
of bringing agents into a repository:
a baseline of how agents do there today (phase 0),
and the repository health
that every later level of trust rests on (phase 1).

## The trust ladder

A repository holds the level it has earned
on its baseline tasks.
A level is earned when agents finish those tasks
with the human role in the table, and no more.

| Level | Agents may | Human role |
| --- | --- | --- |
| L0 | investigate and explain, read-only | reads |
| L1 | fix bugs | reviews every PR |
| L2 | build features from a spec | reviews against the spec |
| L3 | do maintenance in the background, as PRs | reviews |
| L4 | merge low-risk change classes on evidence | spot checks, rollback |

The task horizon is the largest task
agents finish in the repository
without a human stepping in.
Phase 1 is done
when the repository climbs a level
on the same baseline tasks.

## Modes

- **Assess** (the default).
  Find and rank what holds agents back.
  Change nothing in the repository.
  Ends in a report (`templates/report.md`).
- **Address**.
  Only when the user asks to fix findings,
  named or from an earlier report.
  Fix one finding per change,
  and show the before and after.

## Where to look

Each area has a reference
with what to look for,
how to prove a finding,
and how to fix it.
Read a reference when you reach its area,
not up front.

- **Baseline** (`references/baseline.md`).
  Measuring how agents do on the repository's real past tasks,
  and placing it on the ladder.
  Read when the user asks for a baseline or a level,
  or before claiming a fix raised one.
- **Feedback loops** (`references/feedback-loops.md`).
  Setup, test, and run commands,
  check output, warnings, flaky tests,
  error messages, types, and architecture checks.
  Read for every assessment:
  this is where most findings are.
- **Intent** (`references/intent.md`).
  Vision, goals, non-goals, invariants, primitives,
  decisions, and the agent instructions that point to them.
  Read for every assessment,
  and before writing or changing any of these documents.

A full assessment covers feedback loops and intent.
A baseline costs more,
so run it when asked,
or offer it at the end of an assessment.

## Who decides

- The agent decides where to look and how to prove a finding.
  A finding is something it ran or read and can show:
  a command and its output,
  a test that failed on one run and passed on the next,
  a doc that contradicts the code.
  A suspicion it cannot show
  goes under open questions in the report, not under findings.
- The agent does not change the repository while assessing.
  Running the setup, tests, and checks is fine;
  probes that need edits go in a throwaway worktree or scratch copy.
- The user decides which findings get fixed, and in which order.
- Humans own intent.
  The agent never writes a vision, goals, non-goals, or invariants
  as if they were decided.
  It drafts from evidence,
  marks the draft as such,
  and asks the questions only the owner can answer
  (`references/intent.md`).
- Never make a check pass by weakening it:
  no blanket ignores, no deleted or skipped tests,
  no retries that hide a flaky test,
  no lowered thresholds,
  unless the user agrees to that specific change.

## Fix at the source

For each finding,
and for each agent failure or review comment
the user brings,
pick the first rung that works.
The higher rungs age better.

1. **A check or a tool.**
   A lint rule, an architecture test, a type,
   a deterministic test,
   quieter output,
   an error message that says how to fix it.
2. **Written down in the repository.**
   Vision, invariants, decisions, a project playbook with its reasons,
   committed and reviewed like code.
3. **A one-off.**
   Fix it and move on;
   it is not worth a rule yet.

A rule in prose drifts,
because each session reads it a little differently.
A rule in a check holds,
and its message teaches the fix
at the moment it matters.
So prefer rung 1
whenever a tool can express the rule.

## Addressing findings

- One finding per commit or PR,
  so each can be reviewed and reverted on its own.
- Show the fix works:
  the noisy command's output before and after,
  a planted violation the new check catches,
  a flaky test passing a repeated run
  that failed before.
- Make each change traceable to its reason.
  Name the finding in the commit message,
  with a `Prompted-by:` trailer
  linking the PR comment, issue, or report entry it came from,
  so the owner can later see why the rule exists
  and remove it when the reason is gone.
- Prefer the repository's existing tools and conventions
  over adding new ones.
  Propose a new tool before adding it.

## When it is done

- **Assess**:
  the report is delivered,
  each finding has its evidence, its rung, and a rough size,
  and the findings are ranked
  by how much they cost agents on everyday tasks.
  Offer to commit the report
  (default `docs/agent-readiness.md`)
  so the next assessment can compare against it.
- **Address**:
  each fixed finding has its before-and-after evidence,
  the repository's full check command passes,
  and the report, if committed, marks the finding as fixed.

## When an assumption does not hold

- **No setup, test, or check command can be found or made to run.**
  That is the first finding, and the most important one.
  Record what you tried and where it failed,
  and assess what you can read without running it.
- **The test suite takes too long to run repeatedly.**
  Run it once in full,
  and repeat only the tests that failed or are suspected of flaking.
  Say so in the report.
- **No closed PRs or issues to build a baseline from.**
  Ask the user for a handful of representative tasks,
  or skip the baseline and say so.
- **No forge access** (`gh` or `glab` missing or not logged in).
  Use `git log` for the history,
  and ask the user to log in when PR review data is needed.
