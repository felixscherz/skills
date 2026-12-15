# Design: find-complexity

## The idea

Where complexity matters is a question about change,
not about code.
Complex code nobody touches costs nothing;
complex code that changes every week
is where effort, mistakes, and confused agents go.
So the survey starts from the history:
a hotspot is a file high in both change frequency and complexity,
after Adam Tornhill's
*Your Code as a Crime Scene* and *Software Design X-Rays*,
and a coupled pair is two files that keep changing in the same commits.
A pair with no visible link between them
is the change an agent misses:
nothing in the file it edits points to the other one.

The script ranks;
the agent says what each entry is,
from the code and the commits.
The numbers alone produce false hotspots,
such as release config and regenerated files.

## Evidence behind the metrics

- **Change history predicts better than code metrics.**
  Past changes and module age beat size and complexity
  in predicting faults (Graves et al. 2000, TSE).
  Change metrics beat static code attributes
  (Moser, Pedrycz & Succi 2008, ICSE).
- **Relative churn**, churn normalised by size,
  predicts defect density;
  absolute churn much less so
  (Nagappan & Ball 2005, ICSE).
- **Scattered changes** predict faults
  (Hassan 2009, ICSE, change entropy).
  `mean_commit_width` is a cheap stand-in.
- **Change coupling**
  (Gall, Hajek & Jazayeri 1998, "logical coupling")
  correlates with defects
  (D'Ambros, Lanza & Robbes 2009).
- **Ownership:** files with many minor contributors
  have more defects
  (Bird et al. 2011, "Don't Touch My Code!").
- **Complexity as indentation.**
  Indentation tracks the classic complexity metrics
  (Hindle, Godfrey & Holt 2008),
  needs no parser,
  and works in every language.
- **Localisation is what is hard for agents.**
  Agent success falls as a fix spans more files and hunks
  (Agentless, Xia et al. 2024; SWE-bench difficulty analyses),
  which is what change coupling and commit width measure.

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
- **Agent session transcripts**,
  such as where agents failed edits or got reverted.
  They would be the most direct signal for agents,
  but tie the skill to one harness's transcripts.
  Left out for now (2026-12-15).
- **Fix-commit heuristics** (SZZ and the like).
  Finding bug fixes from commit messages is noisy across teams.
- **Static signals of agent confusion**,
  such as reflection, string dispatch, duplicated code, or ambiguous names.
  Weaker evidence than the history;
  `find-friction` and `improve-codebase-for-agents` meet them in the work.
- **Changing anything.**
  It is read-only,
  and I decide which findings become work.

## Decisions

All on 2026-12-15, when the skill was created:

- **A separate skill from `find-friction`.**
  `find-friction` settles findings by trying the work;
  this one measures history.
  Its list is where a friction survey can start.
- **User-invoked.**
  A survey is a separate piece of work I ask for.
- **Only the stronger, mostly git-based signals.**
- **The score is the product of the percentile ranks**
  of revisions and complexity,
  so neither size nor a single large commit dominates.
  A raw product put files changed once at the top.
- **Coupling leaves out commits wider than 30 files**,
  since mass edits couple everything,
  and is ranked by shared commits times degree,
  so a pair seen in many commits outranks a pair seen in four.
- **Not yet tested against a real case.**
  No with/without run exists;
  add one when a survey goes wrong or right in a way worth keeping.
