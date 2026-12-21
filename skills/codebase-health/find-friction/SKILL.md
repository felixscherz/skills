---
name: find-friction
description: User-invoked. Go looking for friction in a codebase on purpose - the places where the code resists change - by trying the work real tasks would do, and end in a ranked list of findings the user can turn into tasks. Use when the user asks to find friction, find what to improve, apply forward pressure on a codebase, or where it is hard to work with, across the codebase or in an area they name, and when they ask why a particular test is awkward to write. Read-only. Not for repository health that holds agents back, such as noisy or flaky tests (improve-codebase-for-agents).
disable-model-invocation: true
argument-hint: "[area or test]"
metadata:
  opencode/autoinvoke: false
  depends-on: deepen
---

# Find friction

Friction is the moment code resists the work:
a good test will not come together,
or a simple change spreads across many files.
It is the cheapest design signal there is,
because it shows up where the design is weak.
Day-to-day work runs into it by accident.
This skill goes to the places that matter most
and pushes on them the way real work would,
so I get a list of work
that would make the codebase easier to change.

## Who decides

- You decide where to probe and how.
  Settle every finding by trying the work,
  not by reading the code for smells.
  Friction you cannot tie to a moment
  where the work resisted,
  in a probe of yours or in a test already written,
  is a guess, not a finding.
- Change nothing.
  Probes run in a throwaway worktree or scratch directory
  and are discarded.
  No commits, no PR.
- Ask only when the scope is too large to cover
  and neither the repository's docs nor its history point anywhere.
- I decide which findings become work,
  and in which order.

## Steps

1. Name the core of the domain:
   the parts whose behavior matters most.
   When I name an area, start there.
   From the history,
   find the files that change most often,
   and the commits that touched many files
   for a small change (`git log --stat`).
   Start where the two overlap,
   a few areas at a time.
   Stop when new probes only repeat causes already found,
   and ask before going wider.
2. Read the existing tests as evidence.
   Every mock, patch, and long setup
   is friction someone already hit and worked around,
   and the patch target names what the code reaches for
   without a way in.
   Count the patch and mock targets across the suite
   (`mock.patch`, `monkeypatch`, `jest.mock`, and the like)
   and rank them by how many tests repeat them.
   Note tests whose setup dwarfs the act and the assert,
   that assert on calls to mocks instead of outcomes,
   that call private functions,
   or that need global state reset between them.
   Areas where these cluster join the ones from step 1.
3. For each wide commit from step 1,
   trace why every file had to change.
   A file that changed only because it knows
   something another file also knows
   is friction.
4. Probe each area by doing the work.
   Write a useful test of a key behavior
   through its public interface,
   and try one or two changes the domain makes likely,
   such as a new case of an existing concept.
   Write down every point where the work resists,
   in one sentence:
   what you tried, what resisted, and where.
   For example,
   "had to patch `requests.post` because `InvoiceClient.__init__` builds its own session".
5. Group the frictions by cause.
   Several signals with one cause are one finding.
   For each finding,
   name the cause (see "Why a test is awkward")
   and the shape that would remove it.
   Where tests carry the friction,
   rewrite the worst one against that shape
   in the throwaway worktree.
   A shape that does not shrink its setup
   is the wrong one.
6. Rank the findings
   by what the friction costs
   against what removing it costs.
   Cost grows with how often the code changes,
   how many callers or people hit it,
   and how far its effect reaches.
   Note findings whose behavior has no tests to pin it.

## When given a test

Answer why that one test is awkward,
instead of surveying.
Mark each line of its setup
with what it compensates for,
name the cause from the list below,
and rewrite the test against the shape that removes it
in a throwaway worktree.
The reply gives the cause first,
then the marked setup,
the shape,
and the test before and after.
When the cause reaches beyond this test,
say which other tests share it.

## Why a test is awkward

Decide the cause before naming a fix.
Not every awkward test asks for a change to the code.

- **Missing seam**:
  the code reaches for time, randomness, I/O, configuration,
  or a collaborator it builds itself,
  and a test has no way to put something else in its place.
  Prefer removing the need over adding a seam:
  pass the value instead of what fetches it
  (`now`, not a clock),
  then split a pure core from a thin shell that does the I/O,
  and only then inject the dependency,
  at a boundary the system really has.
  A seam that only one test wants is not one.
- **Shallow module**:
  callers, and so tests,
  have to build too much state
  or know the order of calls.
  Deepening the module (`/deepen`) removes it.
- **Test at the wrong level**:
  the test pins how the code works
  instead of what it does,
  or reaches past a public interface that would serve.
  Fix the test, not the code.
- **Essential**:
  the setup is the domain's real complexity.
  Leave it, and say so.

## Signals to watch for

Each is something you notice yourself doing.

- A simple change touches many files.
- You reach for a mock or a patch.
- Test setup builds half the system.
- The behavior is only reachable through a private function,
  or the test has to reach into internals.
- You read the implementation to learn how to call it:
  the order of calls,
  which flags matter,
  which errors to catch.
- You copy a sequence or a transformation from another caller.
- New code has two plausible homes, or none.
- You add a special case to make a requirement fit.
- The same check on a string, dict, or flag
  appears in several places.
- You add repeated null checks,
  or have to guess what a missing value means.
- A name sends you into the implementation,
  or one concept goes by two names.

## Done

Nothing is committed and the probes are discarded.
Every finding rests on a moment where the work resisted,
findings with one cause are merged,
and the list is ranked.
A survey that finds no friction worth its cost says so;
that is a valid result.

The reply opens with the top findings,
a sentence each.
Then, for each finding in rank order:
the cause,
the evidence (the tests from step 2,
the moments from step 4, files and lines,
the commits from step 3),
the shape that would remove it,
a rough size,
and whether deepening a module (`/deepen`) would remove it.
It ends with the areas surveyed and the ones left out.
