# Improving <repository> for agents

Proposed <date> at commit <short sha>,
by <harness and model>.
Previous proposals: <link or "none">.

## Summary

<Two or three sentences:
the three changes that would let agents do the most on their own here,
and why those three.>

## Commands

What an agent has to work with today.

| Purpose | Command | Works in a fresh sandbox | Time | Lines on success |
| --- | --- | --- | --- | --- |
| Set up | | | | |
| Check (all) | | | | |
| Check (changed files) | | | | |
| Test (one) | | | | |
| Run, with seeded data | | | | |
| Read a failed CI log | | | | |

## Proposals

Ranked by how often agents hit the problem, times what each hit costs.

### 1. <The change, in one line, as a task>

- **Area**: feedback loops | navigation | intent | access
- **Why**: <the problem and its evidence: the command and an excerpt of its output, file and line, or the doc and the code that contradicts it>
- **Hit by**: every task | most tasks | some tasks | rare tasks
- **Cost per hit**: <what an agent does wrong or wastes today>
- **Change**: <what to add or change, and where>, rung <1 check | 2 written down | 3 one-off>
- **Shows it works**: <the planted violation, the before-and-after output, the repeated run>
- **Size**: small | medium | large
- **Status**: proposed | accepted | rejected | done in <commit or PR>

## Questions for the owner

<Intent the agent could not infer,
with the options the evidence suggests.
Suspicions that could not be proved.>

## Follow-ups

<Work outside these proposals,
such as design friction in the code.>
