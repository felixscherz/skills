---
name: improve-codebase-for-agents
description: Use when the user asks how to improve a repository so coding agents work better in it, or to make it ready for agents - proposing changes for what trips agents up there (noisy test or tool output, flaky tests, tests that need network, secrets, or shared services, a warning backlog, no single command to set up, test, or run, no way for an agent to see its change working, architecture or invariants no check enforces, old patterns agents keep copying, code that is hard to search or navigate, documentation agents cannot reach, a vision, goals, non-goals, or invariants that are not written down) - and when asked to carry out such proposals, turn repeated review comments into checks, or write or change a CONTEXT.md. Not for finding design friction in the code itself (find-friction), and not for writing or changing only a project's vision (vision).
metadata:
  depends-on: vision create-verification-skill
---

# Improve a codebase for agents

Agents are steered mainly by the codebase they work in,
not by the prose they are given.
The checks, the test output, the types,
and the patterns already in the code
do most of the steering.
A codebase that is noisy, flaky, hard to navigate,
or unclear about its direction
cannot be made up for with better prompts or skills:
it needs changing at the source.

The goal of this skill is a set of concrete proposals
for what to change in a repository
so that agents can work in it on their own:
checks that enforce its architecture and invariants,
ways for agents to verify their own work,
documentation they can reach,
and intent written down where they read it.
It is not a grade or a health report.
Every observation it makes
ends in a change the user can accept, reject, or schedule.

## Modes

- **Propose** (the default).
  Find where agents are held back
  and propose what to change, ranked.
  Change nothing in the repository.
  Ends in proposals (`templates/proposals.md`).
- **Implement**.
  Only when the user asks to carry out proposals,
  named or from an earlier set,
  or to turn repeated review comments into checks.
  One proposal per change,
  with the before and after.

## Where to look

Each area has a reference
with what to look for,
how to prove it,
and what to propose.
Read a reference when you reach its area,
not up front.
A full pass covers all four.

- **Feedback loops** (`references/feedback-loops.md`).
  Setup, test, and run commands,
  tests that run without outside access,
  flaky and untrustworthy tests,
  check output, warnings,
  ways for an agent to see its change working,
  types and architecture checks.
  Most proposals come from here.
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
  Vision, goals, non-goals, invariants and the tests that hold them,
  primitives, decisions, areas agents must not touch,
  and the agent instructions that point to them.
  Also read before writing or changing any of these documents.
- **Access** (`references/access.md`).
  Documentation and systems an agent needs
  but cannot reach from its sandbox:
  dependency docs at the pinned version,
  docs for internal services,
  knowledge kept outside the repository,
  CI logs, issues, and runtime logs.

## Who decides

- The agent decides where to look and how to prove what it found.
  Every proposal rests on something it ran or read and can show:
  a command and its output,
  a test that failed on one run and passed on the next,
  a doc that contradicts the code,
  an import that crosses a documented boundary.
  A suspicion it cannot show
  goes under open questions, not under proposals.
- The agent does not change the repository while proposing.
  Running the setup, tests, and checks is fine;
  probes that need edits go in a throwaway worktree or scratch copy.
- The user decides which proposals are carried out, and in which order.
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

## Rank proposals

Rank by how often agents hit the problem
times what each hit costs,
then let the size of the change break ties.
Noisy test output is hit on every task;
a missing architecture check on a few.
Tests that cannot run in a sandbox
cost the whole verification step each time;
a large file costs some context.
Record both in each proposal,
so the user can see why the top three are on top.

## Propose at the source

For each problem,
and for each agent failure or review comment
the user brings,
propose the first rung that works.
The higher rungs age better.

1. **A check or a tool.**
   A lint rule, an import or architecture contract,
   a test that encodes an invariant, a type,
   a deterministic test,
   quieter output,
   a project skill that lets agents run and drive the application,
   an ignore file that keeps generated code out of search.
2. **Written down in the repository.**
   Vision, non-goals, invariants, decisions,
   a project playbook with its reasons,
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
whenever a tool can express the rule,
and name the tool the repository's ecosystem already uses.

A proposal is concrete enough
when the user could hand it to an agent as a task:
what to add or change, where,
and how to show it works.

## Implementing proposals

- One proposal per commit or PR,
  so each can be reviewed and reverted on its own.
- Show the change works:
  the noisy command's output before and after,
  a planted violation the new check catches,
  a flaky test passing a repeated run
  that failed before,
  the test suite passing with the network turned off.
- Make each change traceable to its reason.
  Name the problem in the commit message,
  with a `Prompted-by:` trailer
  linking the PR comment, issue, or proposal it came from,
  so the owner can later see why the rule exists
  and remove it when the reason is gone.
- Prefer the repository's existing tools and conventions
  over adding new ones.
  Propose a new tool before adding it.
- When the proposal is a project skill to run and drive the application,
  tell the user to run `/create-verification-skill`,
  which writes one.

### Turning review comments into checks

When the user asks for it,
read the review comments on recent merged PRs
(`gh pr list --state merged`, then `gh api` for each PR's comments)
and group them by the rule behind them.
A group of three or more
that a tool could check
is a rung 1 proposal;
the rest are candidates for rung 2.
This reads many threads,
so it is not part of a default pass.

## When it is done

- **Propose**:
  the proposals are delivered,
  each with its evidence, how often agents hit the problem,
  what it costs, the change at its rung, how to show it works,
  and a rough size,
  ranked by frequency and cost.
  Offer to commit them
  (default `docs/agent-improvements.md`)
  so the next pass can compare against them.
- **Implement**:
  each carried-out proposal has its before-and-after evidence,
  the repository's full check command passes,
  and the proposals, if committed, mark it as done.

## When an assumption does not hold

- **No setup, test, or check command can be found or made to run.**
  Making one is the first proposal, and the most important one.
  Record what you tried and where it failed,
  and propose what you can from reading the code.
- **The tests need a service, secret, or network you do not have.**
  That is a proposal, not a blocker.
  Record which tests and what they need,
  run the rest,
  and do not ask the user for credentials to get past it.
- **The test suite takes too long to run repeatedly.**
  Run it once in full,
  and repeat only the tests that failed or are suspected of flaking.
  Say so in the proposals.
- **No forge access** (`gh` or `glab` missing or not logged in).
  Use `git log` for the history,
  and ask the user to log in when PR or CI data is needed.
