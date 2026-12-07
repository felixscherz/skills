# Skill rubric

Built from three research lanes
(`research-papers.md`, `research-vendor.md`, `research-practitioners.md`, same folder)
and from the repository's own standards
(`docs/vision.md`, `skills/skill-design/references/*.md`).
Where they agree, the criterion is stated plainly;
where the repository deliberately departs from common advice,
the rubric scores against the repository's choice and says so.

## Scoring

Each criterion scores 0–3:

- **3** — exemplary; nothing to change.
- **2** — sound, with a minor gap.
- **1** — the criterion is partly met; a real defect.
- **0** — missing or works against the criterion.
- **n/a** — does not apply (for example no deterministic step, so no script needed).

Weights reflect how strongly the evidence ties a criterion to outcomes.
Weighted score = sum(score × weight) / sum(3 × weight over applicable criteria), as a percentage.

| # | Criterion | Weight |
|---|---|---|
| C1 | Earns its tokens | 3 |
| C2 | Trigger and routing | 3 |
| C3 | Contracts: assumptions, decisions, done | 2 |
| C4 | Verification against an external signal | 2 |
| C5 | Calibration and proportionality | 2 |
| C6 | Economy and progressive disclosure | 1 |
| C7 | Determinism in scripts | 1 |
| C8 | Activation robustness and invocation control | 1 |
| C9 | Portability and declared dependencies | 1 |
| C10 | Grounding, evaluation, and maintenance | 1 |
| C11 | Safety of side effects | 1 |

Bands: ≥85% strong, 70–84% good, 55–69% needs work, <55% rethink.

## Criteria

### C1 Earns its tokens (weight 3)

Does every part say something a much better model would still need to be told?

Evidence:
SWE-Skills-Bench found 92 of 98 public software-engineering skills had no measurable effect;
SkillsBench gains concentrate where knowledge is missing from pretraining;
repo overviews in AGENTS.md did not help (Gloaguen et al.);
Anthropic splits skills into "capability uplift" (fades with better models) and "encoded preference" (lasts);
the repository's durability test (`durability.md`) asks the same question.

- 3: content is gates, output shapes, named workflows, decision rights,
  environment-specific facts, or gotchas from real failures; no craft tutorial.
- 2: mostly so, a paragraph or two of craft a model would do anyway.
- 1: a sizable share explains how to engineer well.
- 0: mostly restates general best practice.

Look for: explanations of testing, debugging, design heuristics;
"be thorough" exhortations;
rationale that belongs in DESIGN.md.

### C2 Trigger and routing (weight 3)

Does the description load the skill in the situations it was written for, and not in others?

Evidence: agents discover skills only through frontmatter (SkillsBench);
measured default activation ~50% (Spence;
Vercel 56% never invoked);
lexical overlap between sibling skills misroutes (2608.20389);
descriptions that summarise the workflow make the agent "wing it" (Vincent);
Claude Code truncates entries at 1,536 chars and the whole list at ~1% of context, Codex at 2%/8,000 chars — key use case first;
repository: `triggers.md` ("a routing rule, not a summary").

- 3: names situations in the words users and tasks use (phrases, artefacts, "before X");
  states boundaries with named neighbours; no summary of contents; key trigger first; fits budget;
  no plausible request routes to both it and a sibling.
- 2: good, but one missing boundary, a little contents-summary, or a buried lead.
- 1: vague, mostly about contents, or overlaps a sibling.
- 0: would rarely load, or loads in the wrong places.

### C3 Contracts: assumptions, decisions, done (weight 2)

Evidence: 57.9% of decisive agent errors are epistemic, 30.7% acting on an unverified premise (2607.09510);
26% of failed runs claim success; process requirements rarely met (SkillForgeBench);
repository: `contracts.md`.

- 3: says who decides what (user vs agent), what happens when an assumption fails
  (in the failure path, not an upfront checklist), where it stops and waits, and what "done" is with the reply's shape.
- 2: two of the three clearly, the third implied.
- 1: one of them.
- 0: none; the agent decides when it is finished.

### C4 Verification against an external signal (weight 2)

Evidence: no self-correction without external feedback (Huang 2023);
80.2% of agent-written test patches have weak oracles;
Anthropic calls product verification the category with "the most measurable impact";
practitioners: verification-before-completion, doer/checker separation.

- 3: names the concrete evidence that proves the work (a command, a reproduction, a run, an observation, the user's acceptance),
  and separates the doer from the checker where judgement matters.
- 2: requires evidence, loosely specified.
- 1: "check your work" without saying against what.
- 0: none, where the skill's output could be wrong.
- n/a: the skill's output is a question to the user or purely informational with no correctness to check.

### C5 Calibration and proportionality (weight 2)

Evidence: 13 of 87 SkillsBench tasks got worse when a skill imposed a heavy pipeline;
harmful skills override the task's own instructions (SWE-Skills-Bench, up to −17 pts);
stale instruction files override the code 90% of the time — one sentence giving the code precedence fixes it (2610.30571);
Superpowers question fatigue;
newer Anthropic guidance treats ALL-CAPS MUST as a smell and routes hard rules to hooks.

- 3: low freedom only where fragile, judgement elsewhere; gives defaults, not menus;
  scales to the task's size (a fast path for small cases);
  defers to the user's explicit request and the existing code;
  explains a reason where it changes the decision;
  no shouting.
- 2: mostly, one over-rigid or under-specified spot.
- 1: railroads small tasks, or asks the user what the environment can answer.
- 0: one mandatory heavy pipeline regardless of task.

### C6 Economy and progressive disclosure (weight 1)

Evidence: compact skills +19 pts vs comprehensive +0.7 (SkillsBench);
IFScale adherence falls with instruction count;
vendor: <500 lines / ~5k tokens, references one level deep with a read-when cue, critical content first (compaction keeps the first 5k tokens);
counterweight (ACE): keep specific gotchas, cut generic material.

- 3:
  SKILL.md reads in one pass;
  the most important rules come first;
  references each have a "read when" line;
  no duplication.
- 2: a little long or one reference without a cue.
- 1: long, or reads everything up front, or duplicates another skill's material.
- 0: sprawling.

### C7 Determinism in scripts (weight 1)

Evidence: program-form skills beat text skills (ASI, CodeAct, Voyager); top SkillsBench pattern;
vendor script checklist (--help, helpful errors, structured output, idempotent);
repository:
`scripts.md`.
Counterweight: bundled scripts raise vulnerability odds 2.12×;
OpenAI prefers instructions unless determinism is needed.

- 3: every step with one correct answer is a script with a usable interface shown in SKILL.md;
  judgement stays in prose.
- 2: one mechanical sequence left in prose.
- 1: several deterministic procedures reconstructed by the agent each run.
- 0: fragile command sequences in prose that commonly go wrong.
- n/a: no deterministic step.

### C8 Activation robustness and invocation control (weight 1)

Evidence: skills fail to trigger about half the time;
fixes are user invocation, AGENTS.md pointers, hooks, referencing from other skills;
vendor: side-effecting or user-initiated workflows should be user-invoked only;
repository: `harnesses.md` (set it in every harness).

- 3: invocation mode matches the skill's nature (named workflows and side-effecting ones user-invoked;
  situational guidance model-invoked),
  set consistently for every harness;
  important skills have a second path to load (pointer, sibling reference, hook).
- 2: right mode, one harness unset or no fallback path where it matters.
- 1: wrong mode (e.g. a destructive workflow the model may start on its own).
- 0: n/a rarely; 0 if the skill cannot work in its intended mode.

### C9 Portability and declared dependencies (weight 1)

Evidence: spec rules (name ≤64 chars matching the folder, description ≤1024 chars;
claude.ai rejects unknown fields);
repository:
`vision.md` (works in Claude Code, Codex, opencode unless tool-specific), `interfaces.md` (domain verbs, bindings), `AGENTS.md` (depends-on declared, contracts).

- 3: spec-valid;
  no harness-specific assumption, or the tool dependency is stated;
  environment differences resolved through a binding;
  `metadata.depends-on` complete and minimal.
- 2: one small harness or path assumption.
- 1: hard-coded paths, tools or one harness's mechanics without saying so.
- 0: breaks outside one setup.

### C10 Grounding, evaluation, and maintenance (weight 1)

Evidence: self-generated skills −8 to −11.5 pts;
refinement against observed failures +25–30 pts (SkillPlumber);
"no skill without a failing test first" (Vincent);
with/without evals and trigger evals (Anthropic skill-creator);
project-coupled skills drift most;
repository:
DESIGN.md holds idea and decisions;
retire skills no longer relied on.

- 3: content traces to real failures or decisions (DESIGN.md where the idea is not self-evident);
  there is a way to tell it still helps (eval, test scenario, or a check script);
  no time-sensitive facts.
- 2: grounded and documented, no evaluation.
- 1: rationale missing where non-obvious, or contains facts likely to go stale.
- 0: speculative and unmaintained.

### C11 Safety of side effects (weight 1)

Evidence: "Markdown is not a firewall" (2611.27112): only gates held;
26–37% of marketplace skills had a vulnerability;
vendor enterprise checklist (network, credentials, file scope, untrusted content).

- 3: outward-facing or destructive actions (push, post, delete, shared state) wait for the user or are enforced by a script/hook;
  untrusted input (web, PR comments, other sessions) handled as data; no secrets.
- 2: gated, one unguarded edge.
- 1: a destructive step without a gate.
- 0: unsafe by design.
- n/a: the skill has no side effects.

## Skill-type value tiers

Independent of quality, how much does this TYPE of skill tend to pay off in engineering work?

- **Tier A (strong evidence):** verification / definition-of-done;
  debugging discipline (diagnosis before fix);
  requirements and spec adherence;
  environment-specific knowledge (internal tools, niche APIs) with scripts;
  encoded personal preferences: gates, decision rights, output shapes.
- **Tier B (supported):** review and supervision;
  planning and design hand-off;
  orchestration of agents;
  context continuity (handoff, memory);
  repo-workflow alignment;
  learning-from-failure loops;
  human-facing writing quality.
- **Tier C (weak or negative):** generic best-practice craft, repository overviews, auto-generated skills, comprehensive documentation dumps, rigid templates.
