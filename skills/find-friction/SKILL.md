---
name: find-friction
description: User-invoked. Go looking for friction in a codebase on purpose - the places where the code resists change - by trying the work real tasks would do, and end in a ranked list of findings the user can turn into tasks. Use when the user asks to find friction, find what to improve, apply forward pressure on a codebase, or where it is hard to work with, without naming a target. Read-only. Not for repository health that holds agents back, such as noisy or flaky tests (agent-readiness).
disable-model-invocation: true
argument-hint: "[area to focus on]"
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
  where the work resisted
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
   From the history,
   find the files that change most often,
   and the commits that touched many files
   for a small change (`git log --stat`).
   Start where the two overlap,
   a few areas at a time.
   Stop when new probes only repeat causes already found,
   and ask before going wider.
2. For each of those wide commits,
   trace why every file had to change.
   A file that changed only because it knows
   something another file also knows
   is friction.
3. Probe each area by doing the work.
   Write a useful test of a key behavior
   through its public interface,
   and try one or two changes the domain makes likely,
   such as a new case of an existing concept.
   Write down every point where the work resists,
   in one sentence:
   what you tried, what resisted, and where.
   For example,
   "had to patch `requests.post` because `InvoiceClient.__init__` builds its own session".
4. Group the frictions by cause.
   Several signals with one cause are one finding.
   For each finding,
   name the cause and the shape that would remove it.
5. Rank the findings
   by what the friction costs
   against what removing it costs.
   Cost grows with how often the code changes,
   how many callers or people hit it,
   and how far its effect reaches.
   Note findings whose behavior has no tests to pin it.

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
the evidence (the moments from step 3, files and lines,
the commits from step 2),
the shape that would remove it,
a rough size,
and whether deepening a module (`/deepen`) would remove it.
It ends with the areas surveyed and the ones left out.
