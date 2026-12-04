# Agent readiness: <repository>

Assessed <date> at commit <short sha>,
by <harness and model>.
Previous assessment: <link or "none">.

## Summary

<Two or three sentences:
what holds agents back most in this repository,
and the first three fixes.>

Ladder level: <L0-L4, or "not measured">.
Task horizon: <the largest task finished without a human, or "not measured">.

## Commands

| Purpose | Command | Works from a fresh clone | Time | Lines on success |
| --- | --- | --- | --- | --- |
| Set up | | | | |
| Check (all) | | | | |
| Check (changed files) | | | | |
| Test (one) | | | | |
| Run | | | | |

## Findings

Ranked by how much each costs agents on everyday tasks.

### 1. <Finding in one line>

- **Area**: feedback loops | intent | baseline
- **Evidence**: <the command and an excerpt of its output, file and line, or the doc and the code that contradicts it>
- **Cost to agents**: <what an agent does wrong or wastes because of it>
- **Fix**: <what to change>, rung <1 check | 2 written down | 3 one-off>
- **Size**: small | medium | large
- **Status**: open | fixed in <commit or PR>

## Questions for the owner

<Intent the agent could not infer,
with the options the evidence suggests.
Suspicions that could not be proved.>

## Follow-ups

<Work outside this assessment,
such as design friction in the code
or a baseline not yet run.>
