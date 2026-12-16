# Design: find-complexity

## The idea

The complexity that matters to an agent
is what it cannot see from the file it edits.
Finding the right places to change is where agents fail:
success falls as a fix spans more files and hunks
(Agentless, Xia et al. 2024; SWE-bench difficulty analyses).
The history shows those places.
Files that keep changing in the same commits
without naming each other are the edit an agent misses,
and a file whose changes rarely stay in it
sends every task elsewhere.

Hotspots, files high in both change frequency and complexity,
after Adam Tornhill's
*Your Code as a Crime Scene* and *Software Design X-Rays*,
decide where to look first:
complex code nobody touches costs nothing.

The script ranks;
the agent says what each entry is,
from the code and the commits.
The numbers alone produce false findings,
such as release config, version bumps, and coupling already fixed.

## Evidence behind the metrics

- **Change history predicts better than code metrics.**
  Past changes beat size and complexity
  in predicting faults (Graves et al. 2000, TSE),
  and change metrics beat static code attributes
  (Moser, Pedrycz & Succi 2008, ICSE).
- **Scattered changes** predict faults
  (Hassan 2009, ICSE, change entropy).
  `commit_width` is a cheap stand-in.
- **Change coupling**
  (Gall, Hajek & Jazayeri 1998, "logical coupling")
  correlates with defects
  (D'Ambros, Lanza & Robbes 2009).
- **Complexity as indentation.**
  Indentation tracks the classic complexity metrics
  (Hindle, Godfrey & Holt 2008),
  needs no parser,
  and works in every language.

## What it leaves out

- **Cyclomatic, cognitive, and other static complexity metrics.**
  Most of them measure size:
  cyclomatic complexity correlates strongly with lines of code
  (Herraiz & Hassan 2010),
  many metrics lose their value once size is controlled for
  (El Emam et al. 2001; Gil & Lalouche 2017),
  and none predicts how well people understand code
  (Scalabrino et al. 2017/2019).
  Indentation gives the same signal without a parser per language.
- **Ownership.**
  Many minor contributors predict defects
  (Bird et al. 2011),
  but that is about human teams, not about what confuses an agent,
  and on real repositories the main author was often a bot.
- **Churn.**
  Relative churn predicts defect density
  (Nagappan & Ball 2005),
  but the steps never used it,
  and revisions carry most of its signal.
- **Agent session transcripts**,
  such as where agents failed edits or got reverted.
  They would be the most direct signal,
  but tie the skill to one harness's transcripts.
- **Fix-commit heuristics** (SZZ and the like).
  Finding bug fixes from commit messages is noisy across teams.
- **Static signals of agent confusion**,
  such as reflection, string dispatch, duplicated code, or ambiguous names.
  Weaker evidence than the history.
- **Changing anything.**
  It is read-only,
  and I decide which findings become work.

## Decisions

On 2026-12-15, when the skill was created:

- **A separate skill from `find-friction`.**
  `find-friction` settles findings by trying the work;
  this one measures history.
  Their overlap is known and left for now:
  `find-friction`'s first step is a looser version of this script,
  and its step on wide commits overlaps this skill's coupling step.
  I may combine them later.
- **Agents may invoke it, not only I.**
  It began user-invoked,
  as a survey I ask for by name.
  On 2026-12-16 I opened it to model invocation,
  so an agent can run it when a request asks for hotspots
  or change coupling in other words.
  It stays read-only, so loading it unasked changes nothing.
- **Only the stronger, git-based signals.**
- **The score is the product of the percentile ranks**
  of revisions and complexity,
  so neither size nor a single large commit dominates.
  A raw product put files changed once at the top.
  The two percentiles are printed instead of the product,
  which saturates near 1 at the top.

After a council review the same day,
with a trial run on opentelemetry-python and opencode:

- **Agents at the centre.**
  The first version read as defect prediction
  and named agents once;
  every finding now says what an agent changing the code
  would not see from the file it edits.
- **Tests ranked apart from source.**
  Tests took 7 of the top 10 hotspots on opentelemetry-python,
  and test-subject pairs filled the coupling list.
  Coupling counts source files only.
- **Generated files are left out**,
  by `linguist-generated` or a "do not edit" header:
  a generated CI workflow was the top hotspot on opentelemetry-python.
- **Coupling reports both shares**,
  since a small file that always changes with a large one
  is the edit an agent misses,
  and a symmetric degree hid it.
  Three or more files that nearly always move together,
  such as locale files or versions bumped in step,
  are one group instead of a pair for every two of them.
  A group is connected, not complete:
  requiring every pair to qualify broke families such as version files
  into fragments that filled the coupling list again.
  A file that follows several members of a group,
  such as the source locale,
  is reported once as the group's hub.
- **Sweeps are not coupling.**
  Commits that change at most two lines in each of four or more files,
  such as version bumps,
  filled most of the coupling list on opentelemetry-python.
- **The log is read whole, even for an area**,
  since a pathspec picks commits by today's path
  and loses a file's history from before it was moved into the area.
- **Recency on every entry.**
  The best coupling in the trial had already been consolidated upstream;
  without `last_shared` the reply would have proposed done work.
- **Commit width is a median over commits under the cutoff**;
  licence-header and formatter runs made the mean useless.
- **At most five findings worth work**,
  with the domain's own complexity and work already under way
  each in one line,
  since I pick work from the list.
- **Not yet tested against a real case.**
  No with/without run exists;
  add one when a survey goes wrong or right in a way worth keeping.
