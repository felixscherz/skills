# Agent instructions

This repository holds my Agent Skills.
Read `CONTEXT.md` before changing a skill,
and `README.md` for how they are installed.

## Keep skill dependencies declared

Each skill lists the skills it depends on
in `metadata.depends-on` in its `SKILL.md` frontmatter,
as a space-separated string.
A skill depends on another
when it uses it ("the `x` skill", `/x`)
or points into its files (`../x/`).
Naming a neighbour in the description to set a boundary,
or mentioning it in passing,
is not a dependency.

- When a change adds or removes such a reference,
  update `depends-on` in the same commit.
- `skill-contracts.toml` says which skills must not depend on each other.
  Never loosen a contract to make a change pass:
  restate the material instead,
  or ask me.
- When the check misreads a reference as a dependency,
  add the pair to the `ignore` list there,
  with a comment that says why.

The pre-commit hook runs `scripts/check-skill-deps`,
which fails on an undeclared dependency or a broken contract.
Install it once per clone with `prek install`,
and never skip it with `--no-verify`.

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
