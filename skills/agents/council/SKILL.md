---
name: council
description: User-invoked. Get more eyes on something before acting on it - review a piece of work, brainstorm an idea, plan, or draft design to find what the user missed, edge cases, and other ways of doing it, or weigh options on a judgment call - with several read-only agents, each looking from its own side. Use when the user runs /council, or says "brainstorm this", "challenge this idea", "get more eyes on this", or "run a council". Not for spreading the work itself across agents (orchestrate), and not for the shape of a pull request review (review).
disable-model-invocation: true
argument-hint: "[what to look at]"
metadata:
  depends-on: orchestrate
  opencode/autoinvoke: false
---

# Council

I want more eyes on something before I act on it.
It is one of:

- **work to review**, such as a change, a module, or a document:
  the council finds what is wrong with it;
- **an idea to brainstorm**, such as a plan or a draft design:
  the council proposes what I missed,
  edge cases,
  and other ways of doing it;
- **a judgment call**, such as an architecture, an API, or a name:
  the council proposes options and weighs them.

## Pick the lenses

Two to four lenses,
each looking at the thing from a different side.
When I name lenses, use mine.
Otherwise pick them from what is in front of you;
some that have worked,
as examples, not a list to copy:

- for an idea:
  how it fails in practice,
  how it feels to the person who uses it,
  how it fits what already exists;
- for work:
  security,
  edge cases and error handling,
  simplicity,
  performance.

Use different models for the lenses
where the harness offers them.

## Run it

Start one read-only agent per lens, in parallel,
briefed as the `orchestrate` skill says
in "Brief every subagent with my words":
my request verbatim,
the work or the current draft,
where to look,
its one lens,
and that it changes nothing.
Each hands back a short ranked list:
findings with where and why for work,
proposed changes with the reason for an idea.

For a judgment call,
each agent proposes independently;
label the proposals A, B, C,
and have fresh agents score them
without knowing who wrote which.

## Bring it to me

Read the reports as claims,
as `orchestrate` says in "Read every report as claims".
Check each claim that would change the plan
before you pass it on.

Then reply with one merged list,
duplicates dropped:

1. the decisions only I can make, numbered,
   each with your recommendation;
2. the changes or findings you would act on,
   ranked, one line each with its reason;
3. what you checked yourself,
   and what only an agent reports.

For a judgment call,
bring the winner or a merge of the best parts,
with the main dissent.

Change nothing until I have answered.
When a review leads to fixes,
rerun only the lenses that found a blocker,
on what changed;
stop when none is left,
or after three rounds,
and bring me what is still open.
