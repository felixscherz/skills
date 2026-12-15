---
name: find-complexity
description: User-invoked. Find where complexity accumulates in a codebase from its git history - hotspots, the files that are both complex and changed often, and files that change together without pointing to each other - and end in a short ranked list of findings the user can turn into tasks. Use when the user asks to find complexity, hotspots, churn, or change coupling, across the codebase or in an area they name. Read-only. Not for probing code by trying real work (find-friction), and not for repository health that holds agents back, such as noisy or flaky tests (improve-codebase-for-agents).
disable-model-invocation: true
argument-hint: "[area]"
metadata:
  opencode/autoinvoke: false
  depends-on: find-friction
---

# Find complexity

Find what an agent changing this code would not see from the file it edits:
the files that change together although neither names the other,
and the changes that rarely stay in one file.
Hotspots, the files both complex and changed often,
say where to look first.

## Who decides

- You decide what each entry is.
  The numbers only rank;
  a finding needs the reason,
  read from the code and the commits.
- Change nothing.
  No commits, no PR.
- I decide which findings become work,
  and in which order.

## Steps

1. Run `scripts/hotspots`,
   with the area as a path when I name one.
   It prints JSON;
   `scripts/hotspots --help` says what every field means.
   It leaves out docs, data, lockfiles, vendored and generated code;
   when docs or config are the repository's real work,
   rerun with `--no-default-excludes`.
   When the history merges branches instead of squashing them,
   add `--first-parent`.
   When `shallow` is true,
   say so: the counts are cut short.
2. For the coupled pairs and groups,
   source hotspots, and test hotspots,
   read two or three of the commits behind each entry
   and say why the files change.
   Drop what is mechanical:
   version bumps, release config, formatting runs,
   files that change together by design.
   For coupling,
   name what both files know,
   such as duplicated logic,
   or a contract like a format, a key, or an order.
   Coupling without a `static_link` comes first.
   Check `last_shared` and `recent`:
   coupling that stopped may already be fixed.
3. Group what has one cause into one finding,
   and rank by how often the area changes
   against what reducing its complexity would cost.

## Done

Nothing is changed.
The reply holds at most five findings
under "Worth work".
For each:
the files,
the numbers that put it there,
what an agent changing it would not see from the file it edits,
what would reduce it,
and a rough size.
Then one line each under
"The domain's own complexity, leave it"
and "Already being addressed".
One closing line names the window,
the flags used,
what was dropped as mechanical,
and the areas worth probing with `/find-friction`,
which confirms a finding by trying the work.
