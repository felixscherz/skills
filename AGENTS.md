# Agent instructions

This repository holds my Agent Skills.
Read `CONTEXT.md` before changing a skill,
and `README.md` for how they are installed.

## Keep skill dependencies declared

Each skill lists the skills it depends on
in `metadata.depends-on` in its `SKILL.md` frontmatter,
as a space-separated string.
A skill depends on another
when it uses it ("the `x` skill", `/x`),
including a reference of it ("the `x` skill's `references/y.md`").
A skill names another skill,
never a path into its files such as `../x/`:
skills sit in group folders here and are installed flat.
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

## Keep a skill's background in its DESIGN.md

A skill's `SKILL.md` is for the agent that runs it.
The idea behind the skill,
what it deliberately leaves out and why,
and the decisions that shaped it
go in `DESIGN.md` next to it,
for the agent that changes it.
`SKILL.md` never links to `DESIGN.md`,
so running the skill does not load it.

- Read a skill's `DESIGN.md` before changing the skill,
  when it has one.
- When a change goes against the idea,
  or adds what it says to leave out,
  say so and ask me.
- When a change settles a question about the skill's direction,
  record the decision in `DESIGN.md` in the same commit.
  When the decision came from a real failure,
  name it:
  the date, the harness,
  and the session ID or commit,
  so a later change can check whether the failure still happens.
- A skill whose idea its `SKILL.md` already makes plain
  needs no `DESIGN.md`.

## Keep evals in evals/

Runnable eval cases for the skills live in `evals/`,
as `evals/README.md` describes:
`capture-eval` writes effect cases to `evals/tasks/effect/<skill>/`,
and trigger cases are hand-written in `evals/tasks/trigger/`.
This repository is public:
a case that holds code from a private repository
goes in my private evals repository instead,
never here.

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
