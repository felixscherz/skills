# Evaluation: whether a skill earns its place

Most skills change nothing,
and an author who checks their own skill
misses its gaps:
the context left over from writing it
fills in what the skill does not say.
Check a skill from outside
when the user asks for it,
or when deciding whether to retire it.
No run is required before a change is integrated.
In every case, say plainly which tiers ran,
and that none did when none did.

## The cases

- **Real tasks, two or three.**
  Take them from past sessions
  where the agent went wrong without the skill,
  or from captured eval tasks
  whose metadata names the skill they exercise.
  A made-up task tests what the author already expects.
- **At least one held back.**
  The case a rule came from proves nothing about the rule:
  gains on the tasks that drove a revision
  did not predict gains on new ones
  (AFTER, arXiv:2606.23127).
  Keep one case that the skill was not written or revised from,
  and judge on that one.

## Three tiers

Run them in order;
each is cheaper than the next,
and only the last one decides.

1. **Static.**
   `scripts/check-skill-deps`,
   and a look at the description against its neighbours
   (`triggers.md`).
   Free, and catches only what is broken on its face.
2. **Plan-only probe.**
   Give a fresh agent the skill and a real request,
   and ask whether the skill applies,
   which steps it would take,
   and which tools it would use.
   Do it for a few paraphrases of the request,
   and on more than one model.
   A plan that changes with the wording or the model
   is worth a closer look.
   A good probe is not evidence that the skill helps
   (SkillCT, arXiv:2610.38147).
3. **With and without.**
   Run each case in a fresh context:
   without the skill,
   with it,
   and with an unrelated skill of about the same length.
   The third run is the control:
   a random other developer's skill
   scored the same as the developer's own
   (arXiv:2608.10319),
   so a gain over no skill alone
   may come from having any skill at all.
   Keep only what beats both.

## What to run and record

- **At least two models**,
  from the harnesses the skill is used in.
  The same skill helped one model and hurt another
  (arXiv:2608.10319).
- **More than pass or fail.**
  Record tokens, tool calls,
  the size of the diff,
  and how often the agent ran checks.
  A skill that passes one more case
  at a third more tokens and churn
  may not be worth it.
- **For a skill about the user,**
  such as a gate or an output shape,
  pass rate cannot see it.
  Read the transcripts instead:
  did the agent stop where the gate says,
  and did the reply have the shape?
- **For a revision,**
  keep it only if it beats the current version
  on the held-back case.
  Otherwise leave it on its branch.

## Retiring a skill

Rerun the recorded cases
without the skill
when the models in use change.
When the agent passes them without it,
the skill has done its job:
propose retiring it.
A skill about the user retires
when the user no longer relies on what it holds,
not when a model passes without it.
