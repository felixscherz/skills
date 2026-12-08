---
name: cleanup-worktrees
description: User-invoked. Find the git worktrees and local branches that past tasks left behind in a repository, and remove the ones whose work is merged, after the user approves the list. Use when the user asks to clean up, prune, or tidy worktrees or branches, or which of them are stale.
disable-model-invocation: true
argument-hint: "[repository path]"
metadata:
  opencode/autoinvoke: false
---

# Clean up worktrees

Agents start a branch or worktree for every task,
and nothing removes them once the work is merged,
so they pile up.
The risk runs one way:
a stale branch left in place costs nothing,
a branch deleted with unpushed work loses it.
When the evidence is unclear,
keep the branch and say why.

The scope is the current repository
unless I name others.
Remote branches are out of scope
unless I ask for them.

## Who decides

- You take the inventory and classify everything,
  read-only apart from fetching.
- I approve the removal list before anything is removed.
  The approval covers that list only:
  an item found later comes back to me.
- Never remove the primary checkout,
  the default branch,
  the branch checked out in the primary checkout,
  or a locked worktree,
  and never force the removal of a worktree
  with uncommitted or untracked changes.
- Deleting a branch on the remote
  needs my explicit request,
  separate from approving the local cleanup.

## Steps

1. Run `git fetch --prune`,
   so deleted remote branches show as gone.
   Find the default branch with `git symbolic-ref --short refs/remotes/origin/HEAD`,
   and compare everything against the remote's default branch,
   not the local one,
   which may be behind.
2. List the worktrees
   with `git worktree list --porcelain`.
   For each, note its branch or detached commit,
   whether it is locked or prunable,
   the output of `git -C <path> status --porcelain`,
   and the date of its last commit.
   Also list directories under `.worktrees/` that no worktree points to.
3. List the local branches
   with `git for-each-ref refs/heads --format='%(refname:short) %(upstream:short) %(upstream:track) %(committerdate:iso)'`.
4. Classify each branch
   by the first category that fits:
   - **Merged.** The tip is reachable
     from the default branch (`git merge-base --is-ancestor <branch> origin/<default>`),
     or the branch was squash- or rebase-merged:
     `git merge-tree --write-tree origin/<default> <branch>`
     prints the default branch's own tree (`git rev-parse origin/<default>^{tree}`),
     so merging adds nothing.
     A merged PR whose head commit equals the branch tip
     (`gh pr list --head <branch> --state merged --json headRefOid`)
     is the same evidence.
   - **Empty.** The tip is an ancestor
     because the branch has no commits of its own.
     It may be a task that just started.
   - **Gone.** It had an upstream and `%(upstream:track)` says `[gone]`,
     but it is not merged.
     The PR may have been closed without merging,
     so the commits may still matter.
     List them with `git log --oneline origin/<default>..<branch>`.
   - **Local only.** It never had an upstream.
     This is work not pushed yet, not stale work.
     Keep it, however old it is.
   - **Active.** It tracks an existing remote branch.
     Keep it.
5. Classify each worktree by its branch.
   It is a candidate when its branch is Merged,
   when it is detached at a commit reachable from the default branch,
   or when git marks it prunable
   because its directory is gone.
   Any uncommitted or untracked change makes it Keep,
   whatever its branch:
   report the changes.
   Flag a worktree with very recent activity:
   another agent may be using it.
   Leave unregistered directories under `.worktrees/` alone and report them.
6. Present one table:
   the item, its category, the evidence,
   and the proposed action.
   Propose removal for Merged branches,
   their clean worktrees,
   and prunable worktrees.
   Propose nothing for Gone and Empty branches:
   show their commits and let me choose.
   Put the items that need a judgment above the routine ones,
   each on its own line:
   Gone and Empty branches,
   worktrees with recent activity,
   and anything on the remote.
   The routine removals of merged work
   take one combined approval.
   Wait for my approval.
7. Remove only what I approved.
   Record each branch's tip
   with `git rev-parse <branch>` first.
   Remove worktrees before their branches
   with `git worktree remove <path>`,
   then `git worktree prune`.
   Delete ancestor-merged branches with `git branch -d`.
   Use `git branch -D` only for a branch
   proven squash-merged in step 4
   or explicitly approved.
   When a command refuses,
   stop for that item and report why
   instead of forcing it.

## Done

Every approved item is removed,
and nothing else is.
The reply lists what was removed,
with each branch's last tip,
so I can restore one with `git branch <name> <sha>`;
what was kept and why;
and what needs my decision,
such as Gone branches with unmerged commits,
dirty worktrees,
and unregistered directories.
