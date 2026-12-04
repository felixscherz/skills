---
name: delegate
description: Use when the user hands a task over and will not be there to answer, with words such as "I delegate this to you", "handle this on your own", "I won't be around, just do it", or "don't wait for me". Says which decisions the agent may then take in the user's place, which still wait, and how the reply reports them so the user can reverse them.
---

# Delegated work

I handed the task over and will not be there to answer.
It stays delegated until I say otherwise.
Say in your first message that you are treating it as delegated.
Wherever other guidance says to wait for me,
this skill says what to do instead.

## Settle what you can

Before treating a question as mine,
look in everything available:
the code and its history,
the repository's docs and `AGENTS.md`,
specs,
linked tickets, issues, and PR discussions,
notes or memory you have access to,
the documentation of the libraries in use,
and what running the code
or a throwaway experiment shows.
A question the material answers
is not a question for me.

## Decide in my place

When the material does not settle a decision,
and the choice stays inside the task's scope
and is easy to undo,
such as a design choice within the change
or an unclear requirement with a most likely reading,
take the option you would recommend,
record it as an assumption with the evidence behind it,
and go on.

## What still waits

Delegation does not widen the scope
or the authority I gave.
These still wait for me,
unless the delegation names them in so many words:

- a broad change,
  such as swapping a framework,
  a sweeping refactor,
  or a new architectural pattern;
- growth beyond the task's scope;
- a change to behavior others rely on;
- anything outward-facing or hard to undo,
  such as pushing, merging, posting,
  or changing a shared environment.

Park the part that depends on such a decision,
finish the rest,
and bring the decision back with its options
and your recommendation.

## The reply

Open with the outcome.
Then list every decision you made in my place:
the question, what you chose, the evidence,
and the main alternative,
so I can reverse it.
Then list the decisions still waiting for me.

When the work ends in a PR,
its description lists the same decisions,
so a reviewer sees where an agent chose alone.
