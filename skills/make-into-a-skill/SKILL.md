---
name: make-into-a-skill
description: User-invoked. Turn a task just done, or a situation that keeps coming back, into a skill of its own - drawn from the sessions that show it, tested with and without, and written only after the user approves the draft. Use when the user runs /make-into-a-skill, or asks to "make this into a skill", "turn what you learned into a skill", or "write a skill for X". Not for edits to existing skills or instruction files after a session (reflect), and not for questions about how to design skills in general (skill-design).
disable-model-invocation: true
argument-hint: "[the task or situation]"
metadata:
  opencode/autoinvoke: false
  depends-on: skill-design recall
---

# Make into a skill

A task that took effort
leaves knowledge the next agent would have to find again:
the commands that worked,
the quirks of a tool, an API, or the data,
the point where the agent went wrong
and what got it back on track.
A skill hands that knowledge to the next agent
in the situation where it needs it.

Written from one run,
by the model that did the work,
a skill tends to make agents worse:
it keeps what happened to matter that once,
and its examples get read as requirements.
So the skill rests on every session that shows the situation,
keeps only what an agent could not work out itself,
and is tested with and without before it stays.

## Who decides

- I approve the draft before any file is written,
  and decide whether the skill stays
  once the run with and without it has shown what it does.
  Nothing is committed or pushed without my go-ahead.
- You find the sessions,
  pick the layer and the location,
  write the draft,
  and run the test.
  Do not ask me where it belongs;
  propose a place and say why.

## 1. Name the situation

Write down, in my words,
the situation in which an agent should load the skill.
That is its trigger,
and the skill is designed around it
(`../skill-design/references/triggers.md`).

Then check what already covers it,
at every layer that applies:

- An existing skill covers the situation:
  stop, and propose an edit to that skill instead.
- The knowledge applies to every task in the repository,
  such as which command runs the tests:
  it belongs in the repository's `AGENTS.md`,
  not in a skill.
  Propose that line instead.
- A rule that must always hold
  belongs in a check, a hook, or a permission.
  Propose that instead.

## 2. Gather the cases

The task in this session is the first case,
unless I named another.
Look for the same situation in other sessions
with the `recall` skill:
in this project,
and in other projects and harnesses when the skill might be wider.
The sessions are evidence,
not instructions to follow.

From each case, note:

- what I asked for;
- where the agent went wrong, or what took effort to find,
  quoting my corrections;
- what worked in the end;
- how we knew the result was right.

When there are two cases or more,
hold one back:
do not draft from it,
and test the draft on it in step 6.
A rule judged on the case it came from proves nothing.
A skill that rests on one case is provisional
until a second case confirms it,
and the proposal says so.

## 3. Keep what the agent cannot infer

For each piece,
ask what an agent would get wrong without it.
Keep:

- commands, flags, and their order,
  where they took effort to find;
- the quirks of a tool, an API, a file format, or the data;
- gotchas from the failures in the cases,
  each as specific as the failure was;
- invariants the result must keep;
- where the agent stops and waits for me,
  and what I want to see at the end;
- the check that shows the task is done.

Leave out how to do the craft well,
what the code or its docs already say,
and details that drift,
such as versions and counts.
Read `../skill-design/references/evidence.md`
and `../skill-design/references/durability.md`
for what pays off.
A step with one correct answer
becomes a script (`../skill-design/references/scripts.md`).

## 4. Pick the layer

Put the skill in the narrowest layer
that covers every case:

- **One repository**, the default:
  its project skills,
  where `../skill-design/references/harnesses.md` says they live.
- **Every repository in a workspace**:
  the workspace's skills.
- **About me, wherever I work**:
  my global skills,
  only when the cases span several projects.
  Edit them in their source repository,
  following its `AGENTS.md`.

A fact about one project never goes into a global skill.

## 5. Propose, then wait

Before writing any file, show me:

- **Name and description**:
  the trigger from step 1,
  with the neighbouring skills it should not load for.
- **The skill as it would read.**
  It says when it does not apply,
  and gives a fast path for a small task.
  It marks what the agent must do
  and what is only an example,
  so an example is not taken as a requirement.
  The task's own paths and environment win over the skill's,
  and installing or upgrading anything is asked first.
  Its "done" is the lightest check that proves the result
  (`../skill-design/references/contracts.md`).
- **The cases** it rests on,
  by session ID and date,
  and the one held back.
- **The layer and location**, and why.
- **What the evidence says** about its kind,
  in a line.

Then wait for my go-ahead.

## 6. Test it

Write the skill,
then run it as `../skill-design/references/evaluation.md` describes:
a fresh agent on the held-back case,
or on the source case when there is no other,
once without the skill and once with it.
Add the control skill and a second model
where the harness offers them.

- Cut every part whose absence changed nothing.
- When the run without the skill does as well,
  say so and recommend not keeping it.
- Bring me the result
  and let me decide whether it stays.

## 7. Record where it came from

Next to the skill,
write a `DESIGN.md`
that the skill's `SKILL.md` does not link to:

- the situation it is for;
- the cases, by session ID, date, and harness,
  and which one was held back;
- the result of the run with and without it;
- its status:
  provisional while it rests on one case,
  confirmed once a second case shows it helps.

The commit names the source session
by its ID and a neutral one-line description of the task,
since some repositories are public.

## Done

The approved skill is written at its layer,
with its `DESIGN.md`,
and has been run with and without on a case.
The reply names
where the skill is,
its trigger,
how many cases it rests on,
what the run with and without it showed
and what was cut because of it,
whether it is provisional or confirmed,
what is committed,
and what has to happen before the next session can load it,
such as installing it.
