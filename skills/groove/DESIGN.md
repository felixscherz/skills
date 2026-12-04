# Design: groove

## The idea

Experimental.
A way to design Python applications
that AI agents build and maintain,
written as an attempt at a general framework
for FastAPI applications.
It has hardly been tested on real projects yet.
It starts from a question:
if agents do 95% of the development work,
how do I set up the codebase
so they make the right decisions on their own?
The answer it tries is to put the right decisions
into the structure of the codebase:
one name per concept,
one obvious home for every piece of code,
and every dependency on the outside world
visible in a signature.
As with Lauren Tan's Dune,
the shortcut should be the only correct path.

Agents take feedback differently from people,
and Groove is built around that:

- **A rule in CI holds,
  a rule in prose drifts.**
  Each agent session reads prose a little differently,
  so every mechanical rule becomes a check
  in one command.
- **Error messages point to the fix.**
  An agent acts on a message right away,
  so every check says how to fix what it found,
  not only what is wrong.
- **Strictness is cheap.**
  A rule that would wear a human down,
  firing again and again,
  costs an agent nothing.
  Groove can be stricter than a team of people would put up with,
  and uses that.
- **Rules graduate.**
  A rule starts as a review question
  and moves into a check
  once it has proved useful
  and a tool can express it.

Its principles are still being tested.
Agents report where a rule was unclear,
cost more than it gave,
or could be checked but is not,
and that feedback shapes the next version.

## What it leaves out

- **My workflow skills.**
  A project can adopt Groove
  without any of them,
  and an agent working there
  gets everything Groove asks for from Groove alone.
  So Groove depends on none of them,
  not even through an optional pointer,
  and `skill-contracts.toml` checks that.
  Where it needs guidance they also hold,
  it restates it (`f311c8e`),
  and the duplication is expected.
- **Releases and how a service is launched.**
  Groove is about the structure of the codebase;
  references on a release mechanism and an application CLI
  were added and taken out again (`bbbc4fd`).
- **A tool of its own.**
  No runtime, CLI, or config file:
  its principles become real through existing tools
  run in one check command.

## Decisions

- **It loads on its own in a repository that says it follows Groove**
  (`bbbc4fd`),
  with a description written as a routing rule,
  not a list of contents.
