# Shared material: one home for each piece of guidance

Design a skill as part of the set it is installed
with, not on its own.
Before writing one,
look at the skills next to it:
the ones whose triggers sit close to its own
(see `triggers.md`),
and the ones that already explain something it needs.
For a skills repository,
that means reading at least the descriptions of every skill in it.

## Every fact has one home

Each piece of guidance lives in exactly one place,
and everything else that needs it points there.
Copies drift: one gets updated,
the other keeps teaching the old way,
and the agent cannot tell which is right.

- **A repository fact**
  (what the app is,
  where its features live) belongs in the repository,
  such as its `CONTEXT.md`. A skill that needs it reads it
  and does not restate it.
  The verify skills written by `create-verification-skill` name features as `CONTEXT.md` does and hold only how to run, drive,
  and prove them.
- **Guidance
  one skill owns** stays in that skill.
  Another skill that needs it names the skill
  and says when to load it,
  instead of copying the passage.
- **A concept several skills share** lives
  in one reference that each of them points to.
  This is what lets several small skills,
  each with its own trigger,
  approach the same concept from different situations.

## Where shared references live

A skill names another skill, never a path into it.
A path such as `../other/references/x.md`
ties the skill to a file layout:
it breaks when skills are grouped into folders in the source repository,
when they are installed flat,
and when only one of them is installed.
The options:

- **One skill owns the reference,
  the others name the skill and the reference**,
  such as "the `improve-codebase-for-agents` skill's `references/context.md`".
  The agent loads the owning skill by name
  and finds the reference next to it,
  wherever the harness installed it.
  Costs a load.
- **The material lives outside skills**,
  in the repository or a document both can read.
  Right for repository facts.

Whichever you pick, keep the chain shallow.
A skill that loads a skill that loads a third one is fragile;
if that chain appears,
the material probably belongs in one place closer to where it is used.

## When changing shared material

A change to shared material changes the behaviour
of every skill that points to it.
Before changing it, find those skills
(search the repository for the path or the skill name)
and check that the change still fits each of their situations.
