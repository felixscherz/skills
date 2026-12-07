#### agent-readiness (753 chars)

```
Use when the user asks to make a repository ready for coding agents, or how well agents can work in it - what trips them up (noisy output, flaky or network-bound tests, a warning backlog, no single command to set up, test, or run, no way to see a change working, old patterns agents copy, code that is hard to navigate, unwritten goals or invariants), or which trust-ladder level it supports - and to fix such findings, turn repeated review comments into checks, or write or change a repository's CONTEXT.md or AGENTS.md. Not for one failing or flaky test (bug), design friction in the code (the user runs /find-friction), building a verify skill (the user runs /create-verification-skill), adopting Groove (groove), or only a project's vision (vision).
```

#### agent-workspace (584 chars)

```
Use when the user wants to create, join, or change an agent workspace - a per-owner folder of a project's repositories, task worktrees, and agent context, run by a Chief of Staff agent and versioned as a blueprint repository with a workspace.toml - or asks to set one up for a teammate or an agent, clone or add a repository to it, or change its AGENTS.md, Chief of Staff, skills, MCP servers, or harness configuration. Not for ordinary work inside a workspace, not for a single repository's AGENTS.md or CONTEXT.md (agent-readiness), and not for package-manager or editor workspaces.
```

#### bug (394 chars)

```
Use when the user brings a bug, an error, a failing or flaky test, a production incident, or a regression - an error message, a stack trace, a ticket, logs, or a description of what users saw - and asks what is wrong, why it happened, or to fix it. Not for questions about code that works as intended, and not for test or tool noise across a repository that holds agents back (agent-readiness).
```

#### catch-me-up (381 chars)

```
Use when the user says "catch me up", "what did I miss", "where are we", "what do you need from me", or comes back after leaving the agent to work: report what happened in this session since their last message, or since a point they name, and every decision waiting on them. Not for a prompt that carries the session into a new one (handoff), and not for earlier sessions (recall).
```

#### delegate (270 chars)

```
Use when the user hands a task over and will not be there to answer, with words such as "I delegate this to you", "handle this on your own", "I won't be around, just do it", or "don't wait for me". When the work is also spread across subagents, load orchestrate as well.
```

#### design (527 chars)

```
Use when the user wants to work out how to build something before it is built - a feature, a change that does not fit the current model, where functionality lives, how components or services interact, or how something can be tested - and when writing, changing, or building from a spec that records an agreed design. Not for prototypes or changes that follow a pattern the codebase already uses, not for checking whether a finished spec is ready to hand over (goldfish), and not for whether a feature belongs in scope (vision).
```

#### orchestrate (467 chars)

```
Use when work is about to be spread across several agents - before spawning subagents to build, verify, review, or design - and when the user names an orchestration pattern, such as "builder and verifier", "reviewed-stack", "parallel lanes", "best of N", "council of models", "specialist reviewers", or "super team". When the user is also away, load delegate as well. Not for setting up a workspace whose Chief of Staff delegates tasks to worktrees (agent-workspace).
```

#### recall (594 chars)

```
Use when earlier agent sessions might hold the answer - the user asks what was done, decided, tried, or left open ("what did we do yesterday", "did we try this before", "where did we leave off" at the start of a session, "what were the open tickets this week"), refers to an earlier conversation, or before work where an earlier session's decision, dead end, or finding might apply. Not for the user's notes and stated preferences (second-brain; when either might hold it, check both), not for this session (catch-me-up), and not for a review of many sessions (the user runs /session-insights).
```

#### review (397 chars)

```
Use when the user asks to review a pull request, a branch, or a set of code changes, their own or someone else's ("review this PR", "code review", "review my changes", a PR number or URL), or to act on review feedback - PR comments, bot findings, or a reviewer agent's output. Prefer it to a built-in code-review command for these requests. Not for checking a document against the code (goldfish).
```

#### skill-design (593 chars)

```
Use when planning a new Agent Skill or reshaping an existing one - what deserves to be its own skill, what its description should trigger on, which steps become scripts, what it assumes and who decides what, material shared across skills, tools or paths that differ between users, machines, or teams, and where it lives and how it behaves in each harness, such as making it user-invoked only. Not for a project's verify-<app> skill (the user runs /create-verification-skill or /maintain-verification-skill), and not for turning this session's lessons into skill edits (the user runs /reflect).
```

#### unslop (263 chars)

```
Use whenever producing prose a human audience will read outside this session - a PR description or comment, an issue ticket, release notes, docs, an email, a chat message, a blog post - and whenever another skill references unslop. Cuts AI tells from the writing.
```

#### second-brain (notes vault, not this repo) (769 chars)

```
The user's long-term memory, kept as Obsidian notes (personal and work vaults). Use when the user asks what they know, have noted, or decided about something, says to remember, note down, log, or journal something, or a durable fact, preference, or decision worth keeping comes up; use it instead of a harness memory, and before work where their preferences or project context might apply. Also for curating notes (improve, rename, move, link, triage the inbox, clean up tags), review sessions ("review my notes", "maintain the vault"), dreaming sessions ("let's dream", "prune my notes", "find duplicates"), and always inside a vault. Not for what happened in earlier agent sessions (recall), and not for setting up session memory (the user runs /setup-memory).
```

