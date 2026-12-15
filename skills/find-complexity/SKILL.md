---
name: find-complexity
description: User-invoked. Find where complexity accumulates in a codebase from its git history - hotspots, the files that are both complex and changed often, and files that change together without pointing to each other - and end in a ranked list of findings the user can turn into tasks. Use when the user asks to find complexity, hotspots, churn, or change coupling, across the codebase or in an area they name. Read-only. Not for probing code by trying real work (find-friction), and not for repository health that holds agents back, such as noisy or flaky tests (improve-codebase-for-agents).
disable-model-invocation: true
argument-hint: "[area]"
metadata:
  opencode/autoinvoke: false
  depends-on: find-friction
---

# Find complexity

Complexity that sits still costs little.
What costs is complexity that keeps getting changed:
a hotspot,
a file that is both complex and changed often,
and a pair of files that change together
although neither points to the other,
so whoever edits one has no way to know the other needs it too.
The history knows where these are,
better than any reading of the code.
This skill measures them,
then reads the code and the commits
to say what each one is.

## Who decides

- You decide what each hotspot and coupled pair is.
  The numbers only rank;
  a finding needs the reason,
  read from the code and the commits.
- Change nothing.
  No commits, no PR.
- I decide which findings become work,
  and in which order.

## Steps

1. Run `scripts/hotspots` from the repository root,
   with the area as a path when I name one.
   It prints JSON;
   `scripts/hotspots --help` says what every field means.
   It leaves out docs, data, lockfiles, and vendored code;
   add `--exclude` for generated code you find.
   When the window holds too few commits to rank,
   widen `--since`.
   When `shallow` is true,
   say so: the counts are cut short.
2. Drop what only looks hot.
   Read `git log --oneline -- <file>` for each top hotspot.
   A file whose commits are mechanical,
   such as version bumps, release config, or regenerated output,
   is not a finding.
3. For each remaining hotspot, about the top ten:
   - **Why it changes.**
     From the commit messages:
     one concept that keeps changing,
     or many unrelated features passing through.
   - **Where the complexity sits.**
     The deepest-nested and longest functions.
   - **Whether it is accumulating.**
     Complexity now against `complexity_at_window_start`.
   - **Who knows it.**
     Many authors with no main one,
     or one author who holds it alone.
   - **How far its changes reach.**
     A high `mean_commit_width`
     means a change here rarely stays here.
4. For each coupled pair,
   skip a test and its subject,
   and files that change together by design,
   such as a version file and a manifest.
   For the rest,
   read two or three of the commits they share
   and name what both files know:
   duplicated logic,
   or an implicit contract such as a format, a key, or an order.
   A pair with no `static_link`,
   or one that crosses modules,
   comes first:
   it is the change an agent or a newcomer misses.
5. Group what has one cause into one finding,
   and rank by how often the area changes
   against what reducing its complexity would cost.
   Complexity the domain really has is a valid answer;
   say so and leave it.

## Done

Nothing is changed.
Every finding names the numbers that put it on the list
and the reason read from the code and the commits.

The reply opens with the top findings,
a sentence each.
Then, for each finding in rank order:
the files,
the numbers (revisions, complexity now and at the window's start,
coupling degree and shared commits),
why it changes,
what would trip up whoever changes it next,
what would reduce it,
and a rough size.
It ends with the window and the exclusions used,
what was dropped as mechanical,
and the areas worth probing with `/find-friction`,
which confirms a finding by trying the work.
