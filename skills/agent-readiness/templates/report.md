# Agent readiness: <repository>

Assessed <date> at commit <short sha>,
by <harness and model>.
Previous assessment: <link or "none">.

## Summary

<Two or three sentences:
what holds agents back most in this repository,
and the first three fixes.>

Estimated ladder level: <L0-L2>, because <reasons>.
Blocking the next level: <finding numbers>.
L3 and L4: <what in the repository's health allows or blocks them; the decision is the team's>.

## Commands

| Purpose | Command | Works in a fresh sandbox | Time | Lines on success |
| --- | --- | --- | --- | --- |
| Set up | | | | |
| Check (all) | | | | |
| Check (changed files) | | | | |
| Test (one) | | | | |
| Run, with seeded data | | | | |
| Read a failed CI log | | | | |

## Findings

Ranked by how often agents hit each, times what each hit costs.

### 1. <Finding in one line>

- **Area**: feedback loops | navigation | intent
- **Evidence**: <the command and an excerpt of its output, file and line, or the doc and the code that contradicts it>
- **Hit by**: every task | most tasks | some tasks | rare tasks
- **Cost per hit**: <what an agent does wrong or wastes because of it>
- **Fix**: <what to change>, rung <1 check | 2 written down | 3 one-off>
- **Size**: small | medium | large
- **Status**: open | fixed in <commit or PR>

## Questions for the owner

<Intent the agent could not infer,
with the options the evidence suggests.
Suspicions that could not be proved.>

## Follow-ups

<Work outside this assessment,
such as design friction in the code.>
