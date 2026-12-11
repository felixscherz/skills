# Navigation

An agent finds its way around a codebase by searching it
and reading what it finds.
It copies the patterns it finds first,
and every file it opens costs context.
So what a search returns,
and what the agent reads on the way,
steers its work as much as any instruction.

Each section says what good looks like,
how to find out,
and what to propose.

## Old patterns next to new ones

**Good**:
there is one way to do each recurring thing,
such as calling another service, reading config,
or adding an endpoint,
and the code shows only that way.

A half-finished migration leaves two ways side by side.
An agent copies whichever it finds first,
often the old one, since it has more call sites,
and so the migration goes backwards
with every change it makes.

**Find out**:

- Look for two implementations of one job:
  two HTTP clients, two ORMs or query styles,
  two config loaders, two logging setups,
  class and function components, callbacks and async.
  Count the call sites of each.
- Search for markers of an unfinished move:
  `deprecated`, `legacy`, `old_`, `v1`, `TODO: migrate`,
  and commits that started a migration
  (`git log -i --grep=migrat --oneline`).
- Ask which one is the current way
  when neither code nor docs say.
  That is a question for the owner,
  and an intent finding.

**Propose**:
ban the old API with a lint rule
whose message names the new one
(a banned-API or restricted-import rule, a semgrep pattern),
with the existing call sites listed as exceptions
so the count can only go down.
This is a rung 1 fix and holds better than writing the current way down.
Finishing the migration is better still
when it is small enough;
otherwise name it in the proposals as follow-up work.

## Generated and vendored files in the way

**Good**:
a search returns source code people and agents write,
and diffs show the changes that matter.
Generated code, vendored dependencies,
build output, large fixtures, snapshots, and minified files
are either not tracked,
or marked so search tools and diffs skip them.

**Find out**:

- See what a plain search covers:
  `rg --files | cut -d/ -f1-2 | sort | uniq -c | sort -nr | head -20`.
  Directories of generated or vendored code near the top are a finding.
- Search for a common identifier
  and count the hits that come from files nobody edits by hand.
- Check `.gitignore`, `.ignore` or `.rgignore`,
  and `.gitattributes` for `linguist-generated` and `linguist-vendored`.

**Propose**:
stop tracking build output,
add the generated and vendored paths to an `.ignore` file that `rg` and most agent search tools read,
and mark them in `.gitattributes`
(`linguist-generated=true`, `-diff` for large data files)
so forge diffs collapse them.
Keep generated code that must be committed
in a directory of its own,
with a header saying how to regenerate it.

## Very large files

**Good**:
a file holds one concept
and is small enough to read in full.
An agent that opens a file of several thousand lines
either reads it all and loses context,
or reads part of it and misses what matters.

**Find out**:
list the largest source files
(`git ls-files | xargs wc -l 2>/dev/null | sort -nr | head -20`),
and cross them with how often they change
(`git log --format=format: --name-only --since="1 year ago" | sort | uniq -c | sort -nr | head -20`).
A large file that changes often is the finding;
a large file nobody touches costs little.

**Propose**:
split it along the concepts it holds,
not by line count.
That is a refactor the user decides on;
name the file, its size, how often it changes,
and the concepts you see in it.

## Code paths a search cannot follow

**Good**:
an agent can find every caller of a function
and the code behind every name
with a text search or the language server.

**Find out**:
look for the places where that breaks:

- dispatch on strings:
  handler registries keyed by name, `getattr`, `send`, `eval`, reflection
- dependency injection that wires by name or by scanning
- routes, jobs, or plugins found by naming convention or directory scanning
- code generated at build time that is not in the tree
- names built at run time (`"handle_" + event_type`)

For each,
try to find the code that runs for one concrete case
by searching alone,
and note how far you got.

**Propose**:
explicit registration in one place
(a dict, a route table, a typed registry)
so a search for the name finds both ends.
When the dynamic path is worth keeping,
write the convention down where agents read it,
with one worked example of how to follow it.

## Where the code itself is the problem

Brittle architecture,
modules that know too much about each other,
and changes that spread across many files
hold agents back too.
Record what you notice in passing,
with an example,
but finding design friction in the code
is a separate piece of work.
Name it in the proposals as a follow-up
rather than surveying the code here.
