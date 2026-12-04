---
name: agent-readiness
description: Use when the user asks to make a repository ready for coding agents, or to find out how well agents can work in it - what trips them up there (noisy test or tool output, flaky tests, tests that need network, secrets, or shared services, a warning backlog, no single command to set up, test, or run, no way to see a change working, old patterns agents keep copying, code that is hard to search or navigate, a vision, goals, non-goals, or invariants that are not written down), or which trust-ladder level its health supports - and when asked to fix such findings, turn repeated review comments into checks, or write or change a CONTEXT.md. Not for finding design friction in the code itself (find-friction), not for adopting Groove in a Python codebase (groove), and not for writing or changing only a project's vision (vision).
metadata:
  depends-on: vision
---

# Agent readiness

Agents are steered mainly by the codebase they work in,
not by the prose they are given.
The checks, the test output, the types,
and the patterns already in the code
do most of the steering.
A codebase that is noisy, flaky, hard to navigate,
or unclear about its direction
cannot be made up for with better prompts or skills:
it needs fixing at the source.

This skill sets an agent up
to find what in a repository holds agents back,
and, when asked, to fix it.
It covers the repository health
that every level of trust in agents rests on:
feedback an agent can get and trust on its own,
code it can find its way around,
and intent that is written down.

## The trust ladder

A repository holds the level
at which agents finish its tasks
with the human role in the table, and no more.

| Level | Agents may | Human role |
| --- | --- | --- |
| L0 | investigate and explain, read-only | reads |
| L1 | fix bugs | reviews every PR |
| L2 | build features from a spec | reviews against the spec |
| L3 | do maintenance in the background, as PRs | reviews |
| L4 | merge low-risk change classes on evidence | spot checks, rollback |

An assessment estimates the level
the repository's health supports, up to L2,
and names the findings that block the next one.
Say it is an estimate, with the reasons.
The team's experience with agents in the repository
outweighs it:
ask the user how agents have done there,
and let that correct the estimate.

L3 and L4 are not a health result.
They depend on a risk policy,
how reviews and rollbacks work,
and how the team decides which changes may merge on evidence,
none of which an assessment of the repository can see.
Say that the repository's health allows them, or what blocks them,
and leave the decision to the team.

## Modes

- **Assess** (the default).
  Find and rank what holds agents back.
  Change nothing in the repository.
  Ends in a report (`templates/report.md`).
- **Address**.
  Only when the user asks to fix findings,
  named or from an earlier report,
  or to turn repeated review comments into checks.
  Fix one finding per change,
  and show the before and after.

## Where to look

Each area has a reference
with what to look for,
how to prove a finding,
and how to fix it.
Read a reference when you reach its area,
not up front.
A full assessment covers all three.

- **Feedback loops** (`references/feedback-loops.md`).
  Setup, test, and run commands,
  tests that run without outside access,
  flaky and untrustworthy tests,
  check output, warnings,
  seeing a change working,
  types and architecture checks.
  Most findings are here.
- **Navigation** (`references/navigation.md`).
  Old patterns next to new ones,
  generated and vendored files in the way of search,
  very large files,
  and code paths a search cannot follow.
  The shape of a `CONTEXT.md`,
  the entry point that takes an agent to the right code
  without searching,
  is in `references/context.md`;
  read it before writing or changing one.
- **Intent** (`references/intent.md`).
  Vision, goals, non-goals, invariants, primitives,
  decisions, areas agents must not touch,
  and the agent instructions that point to them.
  Also read before writing or changing any of these documents.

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

## Rank findings

Rank by how often agents hit a finding
times what each hit costs.
Noisy test output is hit on every task;
a missing architecture check on a few.
Tests that cannot run in a sandbox
cost the whole verification step each time;
a large file costs some context.
Record both in each finding,
so the user can see why the top three are on top.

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
   an ignore file that keeps generated code out of search.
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
  that failed before,
  the test suite passing with the network turned off.
- Make each change traceable to its reason.
  Name the finding in the commit message,
  with a `Prompted-by:` trailer
  linking the PR comment, issue, or report entry it came from,
  so the owner can later see why the rule exists
  and remove it when the reason is gone.
- Prefer the repository's existing tools and conventions
  over adding new ones.
  Propose a new tool before adding it.

### Turning review comments into checks

When the user asks for it,
read the review comments on recent merged PRs
(`gh pr list --state merged`, then `gh api` for each PR's comments)
and group them by the rule behind them.
A group of three or more
that a tool could check
is a rung 1 fix;
the rest are candidates for rung 2.
This reads many threads,
so it is not part of an assessment.

## When it is done

- **Assess**:
  the report is delivered,
  each finding has its evidence, how often agents hit it,
  what it costs, its rung, and a rough size,
  and the findings are ranked by frequency and cost.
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
- **The tests need a service, secret, or network you do not have.**
  That is a finding, not a blocker.
  Record which tests and what they need,
  run the rest,
  and do not ask the user for credentials to get past it.
- **The test suite takes too long to run repeatedly.**
  Run it once in full,
  and repeat only the tests that failed or are suspected of flaking.
  Say so in the report.
- **No forge access** (`gh` or `glab` missing or not logged in).
  Use `git log` for the history,
  and ask the user to log in when PR or CI data is needed.
