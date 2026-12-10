---
name: ste
description: User-invoked. Rewrite the last answer, or text the user gives, in ASD-STE100 Simplified Technical English, so that it is easy to understand. Use when the user says "ste", "say that in STE", or "simplified technical English". Not for prose meant for an outside audience (unslop).
disable-model-invocation: true
argument-hint: "[text, or nothing for the last answer]"
metadata:
  opencode/autoinvoke: false
---

# Simplified Technical English

I found an answer confusing.
Write it again in ASD-STE100 Simplified Technical English.
The target is the text I give,
or your last answer when I give nothing.

## Keep the content

- Keep every fact, step, and decision of the original.
  Do not add new content.
- Keep code, commands, paths, identifiers, and quoted error messages exactly as they are.
  They are technical names.
- When the original is vague,
  do not hide this with simple words.
  Say what is not known, in one sentence.

## Apply the STE rules

Words:

- Use simple, common words with one meaning each.
  Use the same word for the same thing every time.
- Use technical names and technical verbs of the domain when they are necessary.
- Do not use "-ing" forms, except in technical names.
- Do not use noun clusters of more than three words.
  Break them up with "of", "for", or "in".
- Keep the articles ("the", "a") and other short words.
  Do not leave them out to make a sentence shorter.

Sentences:

- Write one topic in each sentence.
- Procedural sentences: 20 words or fewer.
  Descriptive sentences: 25 words or fewer.
- Use only the simple present, simple past, and simple future tenses.
- Use the active voice.
- Write instructions as commands, one instruction for each sentence.
  Put a condition first: "If the test fails, run ...".
- Write a numbered list for steps that occur in a sequence.

Paragraphs:

- Write one topic in each paragraph.
- Use six sentences or fewer in each paragraph.
- Put the most important information first.

## Output

Give only the rewritten text,
with the same headings and lists as the original
where they help.
Do not explain the rules or what you changed.
