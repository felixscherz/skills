# Design: find-friction

## The idea

Friction is the moment code resists the work,
and it is the cheapest design signal there is.
An agent in the middle of a task
does not notice that it is breaking a principle;
it notices what it is doing:
reaching for a mock,
copying a transformation,
editing a tenth file for a one-line change.
So the signals are written in that form,
and the survey goes looking for them on purpose
by trying the work real tasks would do.

A finding rests on a moment where the work resisted.
Reading code for smells produces opinions;
trying the work produces evidence.

## What it leaves out

- **Changing anything.**
  It is read-only,
  and I decide which findings become work.
- **Repository health that holds agents back**,
  such as noisy or flaky tests.
  That is `improve-codebase-for-agents`.
- **What to do about friction met in other work.**
  `engineering` had a rule for it,
  "When code resists":
  fix friction in the task only when the change needs it,
  otherwise raise it as a follow-up.
  It was dropped on purpose with the split;
  a capable model handles it without being told.
- **The cure for a shallow module.**
  It names the finding and points to `deepen`.

## Decisions

- **User-invoked.**
  Day-to-day work runs into friction by accident;
  a survey is a separate piece of work I ask for.
- **Taken out of `engineering`**
  as the survey playbook and the friction reference (`80a06f9`).
- **Existing tests are evidence** (`5137fb9`).
  Every mock and patch is friction someone already hit
  and worked around,
  so the suite is read and its patch targets counted
  before any probe.
- **One test can be the target** (`5137fb9`),
  to answer why it is awkward,
  with the cause decided before a fix is named.
- **"Essential" is a valid cause.**
  Not every awkward test asks for a code change,
  and a survey that finds nothing worth its cost
  says so.
