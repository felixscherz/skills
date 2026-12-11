# Access

An agent knows what its training gave it
and what it can read or call from where it runs.
Everything else it guesses:
an API from an older version of a library,
an internal service from its name,
a decision from the code around it.
So the documentation and systems a task needs
must be reachable from the agent's sandbox,
or the agent works from memory where it should look things up.

Each section says what good looks like,
how to find out,
and what to propose.

## Documentation for the dependencies in use

**Good**:
an agent can read the docs for the version the lockfile pins,
not the version its training knew best.
For a dependency that changed a lot,
or one too new or too niche for a model to know,
the docs are in reach:
vendored into the repository,
fetched by a documented command,
or served by a tool the harness can call.

**Find out**:

- List the dependencies the code uses most
  and their pinned versions.
  Mark the ones released after a likely training cutoff,
  with major changes since,
  or internal to the organization.
- Look for code that calls a removed or deprecated API,
  or comments like "the docs are wrong here":
  signs agents or people worked from the wrong version.

**Propose**:
a documented way to read each such dependency's docs at its version,
such as a docs command in the task runner,
a link in `CONTEXT.md` to an `llms.txt` or a versioned docs page,
or a documentation tool configured for the project.
Name only the dependencies that need it;
the model already knows the stable ones.

## Internal services and APIs

**Good**:
for each service, queue, or API the code calls
that the organization runs,
an agent can find its contract in the repository
or one link away:
an OpenAPI or protobuf schema,
a generated client with types,
or a page `CONTEXT.md` points to.

**Find out**:
find the outbound calls
(HTTP clients, RPC stubs, queue producers),
and for each one,
try to answer what it accepts and returns
from what the repository holds.
A call you could only understand by guessing
is a finding.

**Propose**:
commit or fetch the schema,
generate a typed client from it,
and link the service's docs from `CONTEXT.md`
with the task that needs them.

## Knowledge kept outside the repository

**Good**:
what agents need to work on the code
lives in the repository, or is linked from it
in a place the agent can open.
Design decisions, runbooks, and domain rules
in a wiki, a chat thread, or someone's head
reach the agent only when someone pastes them in.

**Find out**:

- Collect links from the README, `AGENTS.md`, `CONTEXT.md`,
  code comments, and recent PR descriptions.
  Try to open each one from the sandbox.
  A link that needs a login the agent does not have,
  or that is dead, is a finding.
- Look for PR discussions that cite a decision
  no file in the repository records.

**Propose**:
move what agents need for routine work into the repository
(decision records, playbooks, the glossary),
see `intent.md` for where each goes,
and for what has to stay outside,
a tool the harness can call to read it,
named in `AGENTS.md`.
Ask the owner before proposing to copy anything
that is kept outside on purpose.

## Systems an agent needs while working

**Good**:
an agent can read what it needs to diagnose a problem
without a human relaying it:
the log of a failed CI run,
the issue or ticket a task came from,
and, where the team allows it,
the logs, traces, or errors of a deployed environment.
`AGENTS.md` names the command or tool for each.

**Find out**:
try each one from the sandbox,
with the tools the harness has.
Note which needed a login, a VPN, a manual copy,
or was not possible at all.

**Propose**:
the command or tool for each one that is missing,
named in `AGENTS.md`,
and read-only access where the team agrees.
Access to production systems is the owner's decision:
list it as a question, not a proposal.
