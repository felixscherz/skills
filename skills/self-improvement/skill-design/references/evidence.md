# Evidence: which kinds of skills pay off

Research on Agent Skills
measures tasks with and without a skill,
and most skills turn out to change nothing.
Some help a lot,
and some make the agent worse.
Check a planned skill,
or a section planned for an existing one,
against what the research says
before writing it.

The studies are mostly 2026 preprints,
and they measure pass rates on benchmark tasks.
Take them as strong signals, not as law.
They say little about skills that are about the user,
such as gates and output shapes
(`durability.md`):
a benchmark has no user to wait for.
The one study aimed at personal skills
scores them with a simulated user
that asks only about stated requirements,
so it cannot see whether a preference was kept
(arXiv:2608.10319).
No evidence against such a skill
is not evidence that it fails.

## Push back

When a planned skill or section
matches a kind that does not pay off,
say so before building it:

- **the kind** it matches,
- **the finding** against it,
  with the study,
- **what would make it pay off**,
  such as turning it into a gate,
  moving it into the repository,
  writing it as a script,
  cutting it to the part the agent cannot infer,
  or not writing it at all.

Then ask the user whether to go ahead.
The user decides;
do not reshape or drop it quietly,
and do not keep going without an answer.
When the skill matches a kind that pays off,
say which one in a line,
so the user sees the check was made.

## Kinds that pay off

- **What the agent cannot infer.**
  Niche tools, file formats, APIs,
  data sources and their quirks,
  invariants a result must keep.
  Gains are largest where pretraining covers the procedure least
  (SkillsBench, arXiv:2602.12670:
  +28.8 points in natural science, +11.6 in software engineering).
  The few software skills that helped
  "supplied procedures the agent would otherwise have omitted"
  (SWE-Skills-Bench, arXiv:2603.15401: up to +17.7 points).
- **Gotchas found in real failures.**
  Lessons drawn from failed runs
  beat routines drawn from successful ones
  (ReasoningBank, arXiv:2509.25140),
  and summaries that drop the specifics lose the gain
  (ACE, arXiv:2510.04618).
  Keep a gotcha specific;
  a generic warning is craft.
  Draw it from several cases,
  and from more than one model where you can:
  skills drawn from five tasks transferred better than from one
  (AFTER, arXiv:2606.23127).
- **Gates.**
  A point where the agent stops:
  a diagnosis proven before any fix,
  assumptions checked before acting.
  Most decisive errors of coding agents are epistemic,
  a false premise or a neglected requirement (57.9%),
  and repairing the wrong problem wastes 39% of the work
  (Failure as a Process, arXiv:2607.09510).
- **A check outside the agent that proves "done".**
  One check, sized to the change:
  a command, a test with a real assertion,
  a property of the produced file.
  Self-correction without external feedback fails
  (arXiv:2310.01798),
  26% of failed runs claim success,
  and 80% of agent-written test patches
  have weak or no assertions
  (arXiv:2606.18168).
- **Scripts with sensible defaults.**
  The strongest pattern in SkillsBench,
  and program skills beat text skills
  (ASI, arXiv:2504.06821: +11.3%).
  Keep them small and readable:
  a solver the agent cannot debug made tasks worse
  (`scripts.md`).
- **Which tools and commands to use, in the repository.**
  Agents follow such instructions
  (arXiv:2602.11988: a named tool used 1.6 times per task, against almost never),
  and runs get faster
  (arXiv:2601.20404: -29% median runtime).
  This belongs in the repository's `AGENTS.md`,
  not in a global skill (`durability.md`).

## Kinds that do not pay off

- **Engineering best practice.**
  92 of 98 public software engineering skills
  had no significant effect
  (SWE-Skills-Bench).
  A model knows the craft already (`durability.md`).
- **Overviews of a repository or its architecture.**
  They did not help agents find the files to change
  (arXiv:2602.11988).
- **Comprehensive documentation.**
  Compact and standard skills gained 19 to 21.5 points,
  detailed ones 14.5,
  comprehensive ones 0.7
  (SkillsBench).
  The cost sits in the body:
  it carried 43 of 46 regressions in context cost,
  references that load on demand almost none
  (arXiv:2608.11888).
  Cut what is generic,
  keep what is specific.
- **One mandatory heavy procedure.**
  In the 13 of 87 SkillsBench tasks that got worse,
  the skill prescribed one heavy "correct" pipeline
  with no fast path and no word on when it does not apply,
  displaced a better default,
  or pointed at a solver the agent could not debug.
  Skills whose templates override the task's own instructions
  cost up to 17 points (SWE-Skills-Bench).
  Of 182 runs a skill made costlier,
  67 verified more than the task needed
  and 30 ran a heavy pipeline
  (arXiv:2608.11888).
  Give a fast path,
  size the verification to the change,
  bound every loop,
  say when the skill does not apply,
  and let the task and the existing code win.
- **Examples and defaults that read as requirements.**
  An on-topic skill's examples, defaults, and templates
  were taken as the task's requirements
  in 82 of 125 failures the skill caused:
  46 times the agent did the wrong thing,
  36 times it left out what the example did not show
  (arXiv:2608.11888).
  Mark what is required and what is only an example,
  and let the task's own requirements win.
- **Skills that decide the task's paths or environment.**
  24 runs wrote the result where the skill suggested
  instead of where the task said,
  and 13 more changed packages, the working directory, or versions,
  so the agent checked its work in another environment than the real one
  (arXiv:2608.11888).
  The task's paths and environment win,
  and installing or upgrading anything goes to the user.
- **A profile of the user's preferences, inferred from past sessions.**
  A developer's own inferred profile did no better
  than a random other developer's,
  and a generic skill did better than both;
  6 of 13 developers gained
  (arXiv:2608.10319).
  A preference pays off when the user states it,
  it recurs on related work,
  and it is written as a gate or an output shape
  at the point where it applies,
  not as an always-on style profile.
- **Written once, by a model, without testing.**
  Self-generated skills cost 8 to 11.5 points (SkillsBench),
  and generated `AGENTS.md` files cost success
  and 20% more spend (arXiv:2602.11988).
  Refining a skill against observed failures
  gained 25 to 30 points (SkillPlumber, arXiv:2611.25429),
  but gains on the tasks that drove a revision
  did not predict gains on new ones:
  +14.9 points on its own tasks, -2.7 on held-back ones
  (AFTER, arXiv:2606.23127).
  A skill needs a real case it fixes,
  and a with/without run on a case it was not written from
  (`evaluation.md`).
- **Facts about one project in a global skill.**
  Project-coupled skills drift the most
  (arXiv:2611.04456),
  a skill tuned for one use cost 4.8 to 7.5 points in another
  (AFTER, arXiv:2606.23127),
  and agents followed a stale instructions file over the code
  in 90% of choices (arXiv:2610.30571).
- **Rules that must hold, written as prose.**
  A rules file is advice, not enforcement
  (Markdown Is Not a Firewall, arXiv:2611.27112).
  What must never happen belongs in a permission, a hook, or a check.
- **Another skill on top of many.**
  One to three skills on a task gained 18 to 19 points,
  four or more gained 10 (SkillsBench),
  and overlapping vocabulary between skills misroutes
  (arXiv:2608.20389).
  A new skill must earn its place in the routing table
  (`triggers.md`).

## Questions to ask of a planned skill

1. **What would the agent get wrong without it?**
   Name a real case, from a past session if possible.
   Without one, the skill probably changes nothing.
2. **Could a model infer it?**
   If yes, it is craft;
   leave it out.
3. **Is it about one project?**
   Then it goes into that repository.
4. **Does it say when it does not apply,
   and is there a fast path for a small task?**
5. **How is "done" checked from outside the agent,
   and does the check stop once it passes?**
6. **Which parts must the agent follow,
   and which are examples?**
   Does an example leave out something a task might need?
7. **Does it tell the agent to install, upgrade, or move anything,
   or to put its result somewhere the task did not say?**
8. **Could a script, a hook, or a permission do it instead of prose?**
