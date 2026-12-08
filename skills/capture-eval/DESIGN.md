# capture-eval

## Idea

Real sessions make the best evals:
the problem was real,
the fix was accepted,
and the starting state is known.
The skill turns one into a Harbor task,
and holds only what is specific to capturing:
finding the source,
an instruction that does not carry the answer,
a solution that replays the real result,
and a done check of oracle passes, null agent fails.

## Decisions

- **Harbor carries the format.**
  `harbor task init` scaffolds,
  `harbor lint` checks the files and config,
  `harbor run -a oracle` and `-a nop` give the done check,
  network policy and `[verifier.env]` are task config,
  and RewardKit grades prose against judge criteria.
  Harbor's docs and its own task-authoring skill
  hold the craft of writing tasks,
  so this skill does not restate it.
  An earlier draft specified the format,
  a hand-rolled LLM judge,
  and an audit script for most of what `harbor lint` already checks;
  all of that went away.
- **No default location for evals.**
  Where tasks live differs between repositories,
  so the agent asks unless the context says.
- **A task names the skill it exercises** (2026-12-08).
  Judging a skill on the case it was written from proves nothing
  (AFTER, arXiv:2606.23127),
  so captured tasks that name a skill
  become the held-back cases in `skill-design`'s `references/evaluation.md`.
- **Tests must fail on constant and random output** (2026-12-08),
  next to the null agent,
  as AFTER's quality gate requires.
- **User-invoked only.**
  Capturing an eval is a workflow I start on purpose.
- **Left out for now:**
  - Visibility tiers
    (a sanitized copy on a dummy domain,
    and a confidential in-place copy pinned to a commit
    with only zero-data-retention endpoints).
    Harbor's Docker builds do not appear to support BuildKit secrets,
    so a confidential tier would snapshot the repository into the task
    or use a prebuilt private image.
    A sanitized tier would need an audit for leaks
    that `harbor lint` does not do,
    and a clean audit would still not prove a task sanitized.
  - A skill-trigger mode
    that checks whether an agent loads a skill on its own.
    Its tests need the agent's trajectory,
    and it is unchecked whether the verifier can read it.
