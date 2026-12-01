# Agent instructions

This repository holds my Agent Skills.
Read `CONTEXT.md` before changing a skill,
and `README.md` for how they are installed.

## Integrate a finished change

Work on a branch as usual,
and commit each verified step.
A finished change goes straight to `main`,
not through a pull request.

When a feature or fix is ready and committed,
offer to integrate it,
and wait for my answer.
Never integrate without my yes.
"Integrate the change", or words to that effect,
is that yes, whether or not you offered first.
On a yes:

1. Fast-forward `main` to the branch,
   after pulling `main`,
   and push `main`.
   When it cannot fast-forward,
   stop and tell me.
2. Delete the branch,
   and its worktree when it has one.
3. Install the change:
   `npx skills update -g` for changed skills,
   or the `add` command from `README.md`
   when the change adds a skill,
   since `update` does not pick up new skills.
4. Check that every changed skill's installed copy matches the repo:
   `diff -rq --exclude=.DS_Store skills/<skill> ~/.agents/skills/<name>`.

Report what was pushed and installed.
Skills installed from a local path,
which `update` lists as not checked,
are outside this repository:
leave them alone.
