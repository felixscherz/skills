# Harnesses: one skill, the same behavior everywhere

My skills run in Claude Code, Codex, and opencode.
Each harness reads the same `SKILL.md`,
but each sets harness-level behavior its own way,
and a setting made for only some of them
leaves the harnesses behaving differently.

## Where a skill lives

- **Global**,
  useful across repositories:
  in my skills repository,
  installed flat with `npx skills`,
  so names must be unique across it.
  Its `README.md` and `AGENTS.md` say how to change and install one.
- **Project-local**,
  specific to one repository:
  `.agents/skills/<name>/SKILL.md`,
  which most harnesses read.
  When the repository already keeps skills
  in `.claude/skills` or `.opencode/skills`,
  follow that instead,
  and do not move existing skills unless asked.

## Settings

Harnesses ignore frontmatter fields they do not know,
so a harness-specific field is safe to add.

When a skill must be user-invoked only,
disable model invocation in every harness:

```yaml
disable-model-invocation: true   # Claude Code
metadata:
  opencode/autoinvoke: false     # opencode
```

Codex does not read this from the frontmatter.
It needs `agents/openai.yaml` in the skill directory:

```yaml
policy:
  allow_implicit_invocation: false
```

The same goes for any other harness-level setting:
check how each harness expresses it,
and set all of them.
`argument-hint` (Claude Code) shows a hint
when the user passes arguments.
