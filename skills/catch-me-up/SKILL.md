---
name: catch-me-up
description: Catch the user up on the whole session - why it started, what has happened, and where it stands now - and lay out every decision waiting on them so they can make it from the reply alone. Use when the user says "catch me up", "what did I miss", "where are we", "what do you need from me", "what are we doing", or comes back after leaving the agent to work.
---

# Catch me up

I left the agent working and I am back.
I may not remember why we started this session,
or even my last message.
Tell me what we set out to do,
what has happened since,
and where it stands now,
so that I understand it and not only where it stands,
and give me every decision that waits on me
with what I need to make it from this reply.

## Gather

This turn is read-only:
do not change code,
start jobs,
or post anything.

- Start from the beginning of the session,
  or from the point I name.
  Find what I first asked for and why,
  and how that goal changed along the way.
  Notifications and results from subagents
  are not my messages.
- Collect your own work since then,
  what subagents and background jobs reported,
  and messages from anyone else in this session.
- Check the current state of every pull request,
  CI run, job, and agent the session touched
  instead of trusting what you remember of it.
  Say "not checked" where you could not look.
- Find every decision that still waits on me,
  whenever it was raised.
  A decision is something only I can do:
  a product or scope choice,
  an approval,
  something irreversible or outward-facing,
  or access you lack.
  Work you can still do yourself is not a decision.
  Never invent one to fill the list.

## The reply

Open with one sentence
that says how many decisions wait on me,
or that none do.
If nothing happened and nothing waits, say so and stop.

**Why we started.**
The goal of the session in a sentence or two,
in my words,
and how it changed if it did.

**What happened.**
One bullet for each thing I asked for:
what came of it,
what it changes for me or for users,
and whether it is done, still running, failed, or not verified.
Say whether you saw that status yourself
or a subagent or job reported it.
For a failure,
give its cause
and whether it changed the outcome.
For a large change,
name the one or two parts most worth my reading,
and why.
When I need to understand how a change works
to judge it,
explain that in a sentence or two,
or a small diagram
when a picture is clearer than sentences.
Leave out work that changed nothing for me,
work that a later change replaced,
and how you went about it.
Use plain words and the names I would use,
not hashes, paths, or commands,
unless I need one to act.

**Where we are.**
How far the session is from its goal,
what is left,
and what happens next without me.

**Decided for me.**
The choices you made in my place that still stand
and that I have not confirmed,
each with what you chose and the main alternative,
so I can reverse them.
Leave this out when there are none.

**Waiting on me.**
A numbered list,
riskiest first,
so I can answer by number.
For each:

- the question, phrased so "yes" accepts your pick;
- your pick and the evidence behind it;
- what would make your pick wrong;
- the other options,
  each with what it gets me and what it costs;
- what cannot be undone,
  and what has to happen first;
- a link to the pull request, issue, or run it is about.

Write "unknown" for a fact the decision needs and you do not have.
When several items share one decision,
such as a set of pull requests to merge,
ask it once and list the items under it.

Spend the words on the decisions, not the story:
keep the story short,
and give each decision the room it needs,
however many there are.
