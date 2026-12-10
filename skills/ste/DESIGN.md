# ste: design

## Idea

Sometimes an answer is correct but hard to follow.
ASD-STE100 is a controlled language for technical text:
short sentences, one meaning for each word, one instruction for each sentence.
This skill rewrites a confusing answer in it, on request.

## Decisions

- **User-invoked only.**
  STE is a reader's tool for one confusing answer,
  not a default style.
  An agent that loads it on its own would flatten answers I did not ask about.
  Set for Claude Code, opencode, and Codex (`agents/openai.yaml`).
- **No dictionary.**
  The real standard has a dictionary of approved words.
  The skill does not ship it:
  it is large, and the gain is in the writing rules.
  The rules ask for simple words with one meaning instead.
- **Content before form.**
  A rewrite must not drop or add facts,
  and must not make a vague answer look clear.
  STE often shows where the original was vague;
  the rewrite says so.
- **Separate from unslop.**
  unslop gives prose for an outside audience a human voice.
  STE removes voice for clarity.
  The two goals conflict, so they are two skills with no dependency.

## Status

An experiment, started 2026-12-11.
Retire it if I stop using it.
