# Design: design

## The idea

I stay in the loop for design,
but not for every decision in it.
I settle the requirements and the scope,
the agent works out the design on its own,
and I accept or reject the result.
An agent does not build a design I have not agreed to.

A design can be recorded in a spec,
which is the hand-off to whoever builds it,
often an agent without the conversation behind it.

The posture differs on purpose
from autonomous playbooks such as Lauren Tan's pstack,
which `engineering`'s playbooks were modelled on:
those aim for full autonomy,
this keeps design decisions with me.

## What it leaves out

- **An implementation plan.**
  A spec says what to build and why,
  not in which steps.
  Current models choose their own steps well from a spec,
  and slicing it into a fixed plan first takes that judgment away.
  `engineering` had a plan-from-a-spec playbook
  and dropped it for this reason (`14f3316`).
- **Prototypes.**
  A prototype suspends the design gate:
  the agent builds and I react to results.
- **How to design well.**
  Domain modelling and module design are craft.

## Decisions

- **Design is the process; the spec is its optional artifact.**
  A design that fits in a few lines
  is agreed in the conversation and built in it.
- **`NORMATIVE` marks what must be built exactly as written.**
  Everything else is guidance the builder adapts and reports.
  Without the marker,
  a builder treats every line as binding
  or every line as a suggestion.
- **Requirements are asked once, at the start,
  and facts are never asked.**
  An agent that checks in on each decision
  hands the design back to me.
- **A broad change is named for my approval**,
  such as a new framework or pattern,
  or a change to behavior others rely on,
  because it reaches beyond the design at hand.
- **Taken out of `engineering`**
  as the design playbook, the spec reference,
  and building from a spec, in one skill (`ee5da58`),
  so writing a spec and building from one
  share one definition of it.
