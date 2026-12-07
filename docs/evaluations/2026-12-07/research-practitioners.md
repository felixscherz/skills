# Practitioner and ecosystem research on Agent Skills (as of 2026-12-07)

Lane: blog posts, articles, popular skill collections, marketplaces/install stats, HN/Reddit discussion.
Academic papers and vendor docs are covered by other agents;
where a practitioner source summarizes a paper it is noted as such.

Legend:
- **[READ]** = page fetched and read (through a fetch tool that summarizes the page;
  quotes are as returned by it).
- **[SNIPPET]** = known only from search-result snippets or a secondary write-up;
  not verified against the primary.

---

## 1. Sources

### 1.1 Foundational practitioner writing

**S1.
Simon Willison, "Claude Skills are awesome, maybe a bigger deal than MCP"** — 2025-10-16 — https://simonwillison.net/2025/Oct/16/claude-skills/ [READ]
- Skills = "Markdown with a tiny bit of YAML metadata and some optional scripts";
  each costs "a few dozen extra tokens" at start-up, body loads only when relevant.
- Biggest dependency is a coding environment (filesystem + exec).
  "Almost everything I might achieve with an MCP can be handled by a CLI tool instead."
- Predicts "a Cambrian explosion in Skills which will make this year's MCP rush look pedestrian."
- Implied authoring advice: keep simple;
  add scripts only "if they'll help make things more reliable or efficient";
  ship validators the model can run (Slack GIF skill checks file size and retries);
  skills are easy to iterate on.
- Warns sandboxing/prompt injection risk grows with skills.

**S2. Simon Willison, tag page "skills"** — https://simonwillison.net/tags/skills [READ]
- 16 posts, 2025-10 to 2026-10, incl.
  "Agent Skills" (2025-12-19: spec is tiny/under-specified, Codex adopted), OpenAI quietly adopting skills (2025-12-12), Skills in OpenAI API (2026-02-11), Donating Agent Skills to the AAIF/Linux Foundation (2026-10-22), "LLMs for new programming languages" (2025-11-07: new languages should ship a skills-style doc).

**S3.
Simon Willison, "Experimenting with Starlette 1.0 with Claude skills"** — 2026-03-22 — https://simonwillison.net/2026/Mar/22/starlette/ [READ]
- Used skill-creator to "Build a skill markdown document for this release which includes code examples of every feature";
  Claude cloned the repo itself.
- Point: skills close the gap between training data and new/breaking library versions (e.g. `on_startup` -> lifespan).
  Library-version reference skill is the clearest win.

**S4.
Jesse Vincent (obra), "Superpowers:
How I'm using coding agents in October 2025"** — 2025-10-09 — https://blog.fsck.com/2025/10/09/superpowers/ [READ]
- SessionStart hook injects a bootstrap: skills exist, find via script, "If you have a skill to do something, you _must_ use it to do that activity."
- Workflow: brainstorm -> plan -> implement (worktree, subagent per task + code review, RED/GREEN TDD) -> PR/merge/stop.
- "TDD for skills": test new skills on subagents.
  Quiz-style tests were misleading ("quizzing the subagents like they were on a gameshow");
  realistic pressure scenarios (time pressure "Every minute costs $5k", sunk cost) worked.
- Uses Cialdini persuasion principles (authority, commitment, scarcity, social proof...) in skill wording, citing a study with Dan Shapiro.
- Mined 2,249 memory files for skills;
  pressure testing showed only 1–2 new skills were actually needed.

**S5.
Jesse Vincent, "Superpowers 2.0 came out yesterday and might already be obsolete"** — 2025-10-12 — https://blog.fsck.com/2025/10/12/superpowers-20-came-out-yesterday-and-might-already-be-obsolete/ [READ]
- The hardest part of Superpowers is the bootstrap that gets Claude to use skills on its own;
  native skills might remove it, but autonomous activation failed in his tests at the time.

**S6.
Jesse Vincent, "Claude Code skills not triggering?
It might not see them."** — 2025-12-17 — https://blog.fsck.com/2025/12/17/claude-code-skills-not-triggering/ [READ]
- Skill name+description list in the system prompt is capped (default 15,000 chars ≈ 4k tokens as of Claude Code 2.0.70);
  overflowing skills silently disappear and Claude is told not to use unlisted skills.
- Fix:
  `SLASH_COMMAND_TOOL_CHAR_BUDGET=30000`;
  better fix: shorter descriptions, merge rarely used skills.

**S7.
Jesse Vincent, "Superpowers 4"** — 2025-12-18 — https://blog.fsck.com/2025/12/18/superpowers-4/ [READ]
- "I revised skill descriptions to contain _only_ information about when to use the skill."
- Failure observed with Opus 4.5:
  Claude would claim to use a skill and then "winging it without actually reading the skill",
  which he believes was "mostly caused by skill `description` fields that explain what a skill does".
- Review split into two agents: spec-compliance review then code-quality review, both as loops.
- Added end-to-end tests of skill usage ("not a proper evals suite") used to improve triggering.

**S8. obra/superpowers `writing-skills/SKILL.md`** — current main — https://raw.githubusercontent.com/obra/superpowers/main/skills/writing-skills/SKILL.md [READ]
- Description starts "Use when...", lists triggers/symptoms, "never summarizes the skill's workflow" (else the agent "follows it instead of reading the skill");
  third person;
  searchable keywords (error strings, symptoms, tools);
  <1024 chars.
- Heavy reference (100+ lines) into separate files;
  "One excellent example beats many mediocre ones";
  flowcharts only for non-obvious decisions.
- Iron Law: "NO SKILL WITHOUT A FAILING TEST FIRST" — RED (run scenario without skill, record rationalizations verbatim), GREEN (minimal skill), REFACTOR (close loopholes).
- Discipline skills need ≥3 combined pressures;
  technique/pattern/reference skills tested differently (application, recognition, retrieval).
  Micro-tests: 5+ reps per variant with a no-guidance control.
- "Match the form to the failure": rule violations -> prohibition + rationalization table + red flags;
  wrong output shape -> positive recipe;
  omitted elements -> REQUIRED template field;
  conditional behavior -> conditional keyed to an observable predicate.
  "Exemption clauses don't scope."

**S9. obra/superpowers README** — https://raw.githubusercontent.com/obra/superpowers/main/README.md [READ]
- Skills: test-driven-development, systematic-debugging, verification-before-completion, diagnosing-superpowers, brainstorming, writing-plans, executing-plans, dispatching-parallel-agents, subagent-driven-development, requesting-code-review, receiving-code-review, using-git-worktrees, finishing-a-development-branch, writing-skills, using-superpowers.
- "Mandatory workflows, not suggestions";
  plans written for "an enthusiastic junior engineer with poor taste, no judgement, no project context";
  claims agents work "a couple hours at a time without deviating from the plan." No benchmarks.
  Notes "skills and plugins don't provide any feedback to creators."

**S10.
Jesse Vincent, "What a year"** — 2026-10-09 — https://blog.fsck.com/2026/10/09/what-a-year/ [READ]
- ~300k GitHub stars, #1 third-party Claude Code plugin, >1.1M installs;
  ~50M clones/2 weeks from 1.95M unique IPs.
- 7.0: rebuilt brainstorming that "steps aside more when users already know what they want";
  6.4.2 redid planning "to work better with the latest models";
  "constantly tuning and tweaking" as models change.
- "good process management and guidance still gets a better end result than just letting the model do its thing without supervision."
- [SNIPPET] issue #2530 "v7's brainstorm questions are rather annoying" (50 comments) led to 7.0.1/7.0.2 retunes (https://theterminal.space/software/superpowers-brainstorming-retune-issue-2530, fetch timed out).
  Lesson: interview-style skills must scale their questioning to how much the user already knows.

**S11.
Matt Pocock, mattpocock/skills README ("Skills For Real Engineers")** — https://raw.githubusercontent.com/mattpocock/skills/HEAD/README.md [READ]
- Organized by failure mode: misalignment -> grilling;
  verbosity -> shared glossary ("might be the single coolest technique in this repo");
  code doesn't work -> feedback loops (types, browser, red-green-refactor);
  ball of mud -> design every day.
- "Small, easy to adapt, and composable. They work with any model."
- Explicit split:
  **user-invoked** skills (orchestrate, typed as /cmd) vs **model-invoked** skills (reusable discipline).
  Rule: "A user-invoked skill may invoke model-invoked skills, but never another user-invoked one."
- Engineering skills: ask-matt (router), grill-with-docs, triage, improve-codebase-architecture ("a survey,
  not a rescue"), setup-matt-pocock-skills (per-repo config), to-spec, to-tickets (tracer bullets with blocking edges), implement, implement-spec (subagents across ready tickets), wayfinder (large work as a map of decision tickets), retro (environment improvements after a session), prototype, diagnosing-bugs (phase-gated, ends in regression test), research (cited markdown, background agent), tdd, domain-modeling, codebase-design (deep modules), code-review (two axes:
  Standards and Spec, parallel subagents), pr (body shape incl. merge-danger call), wizard (bash wizard for human-only steps).
  Productivity: grill-me, handoff, teach, to-questionnaire, wait-what, grilling, writing-for-agents.

**S12.
Addy Osmani, "Agent Skills"** — 2026-05-03 — https://addyosmani.com/blog/agent-skills/ [READ];
repo README https://raw.githubusercontent.com/addyosmani/agent-skills/main/README.md [READ]
- "Process over prose. Workflows over reference. Steps with exit criteria over essays without them."
- "Anti-rationalization tables are pre-written rebuttals to lies the agent hasn't yet told."
- Verification required;
  passing tests are evidence not proof.
  Scope discipline: "touch only what you're asked to touch." "The longer the run, the more the senior-engineer scaffolding has to be enforced rather than suggested."
- Lifecycle taxonomy:
  Define (interview-me, idea-refine, spec-driven-development, constraint-driven-development) / Plan / Build (incremental-implementation, TDD, context-engineering, source-driven-development, doubt-driven-development, frontend-ui, api-and-interface-design) / Verify (browser-testing-with-devtools, debugging-and-error-recovery) / Review (code-review-and-quality, code-simplification, security-and-hardening, performance-optimization, accessibility) / Ship (git-workflow, ci-cd, deprecation-and-migration, documentation-and-adrs, observability, shipping-and-launch);
  plus a router (using-agent-skills).
- No benchmarks. HN thread on it (S27) is notably skeptical.

**S13.
Thariq (Anthropic Claude Code team), "Lessons from Building Claude Code:
How We Use Skills"** — 2026-03-17 — X article;
read via gist copy https://gist.github.com/Danm72/467f6d6cd193d19c0042371866d53b75 [READ, secondary copy]
- Practitioner view from a team running "hundreds" of skills.
  Nine categories:
  Library & API Reference;
  Product Verification (e.g. signup-flow-driver, tmux-cli-driver);
  Data Fetching & Analysis;
  Business Process & Team Automation (standup-post, weekly-recap);
  Code Scaffolding & Templates (new-migration);
  Code Quality & Review (adversarial-review, code-style);
  CI/CD & Deployment (babysit-pr, deploy, cherry-pick-prod);
  Runbooks (oncall-runner, log-correlator);
  Infrastructure Operations (dependency-management, cost-investigation).
- Tips: "Don't state the obvious" (only what pushes Claude off its defaults);
  "The highest-signal content in any skill is the Gotchas section", grow it from failures;
  progressive disclosure via files;
  "Avoid railroading Claude";
  store setup in config and ask the user when missing;
  "the description field is for the model";
  persist skill memory outside the skill dir (upgrades delete it;
  use `${CLAUDE_PLUGIN_DATA}`);
  ship helper scripts so turns go to composition;
  on-demand hooks activated by a skill (/careful, /freeze);
  measure usage with a PreToolUse logging hook to find undertriggering skills;
  marketplace curated organically, redundancy is the main risk.

**S14.
Armin Ronacher, "Skills vs Dynamic MCP Loadouts"** — 2025-12-13 — https://lucumr.pocoo.org/2025/12/13/skills-vs-mcp/ [READ]
- Moved all MCPs (incl.
  Sentry, Playwright) to skills;
  skills "outperform" deferred MCP loading in his experience.
- Prefers agent-written, agent-maintained skills for tools he controls;
  asks the agent to update the skill when it breaks.
- Failure mode: staleness — MCP/tool descriptions change and hand summaries go stale (Sentry change made old notes "a hindrance").
  MCP descriptions are "too long to eagerly load" yet "too short to really tell the agent how to use it."

**S15.
Shrivu Shankar, "How I Use Every Claude Code Feature"** — 2025-11-02 — https://blog.sshh.io/p/how-i-use-every-claude-code-feature [READ]
- "Skills are the right abstraction"; formalize the scripting model over CLIs.
- CLAUDE.md: start small, add rules from observed mistakes;
  pair every "never" with an alternative;
  bare file-path mentions get ignored — say when and why to read.
- Long lists of custom slash commands are an anti-pattern ("magic commands").
- Custom specialist subagents "are a brittle solution";
  prefer "Master-Clone" over "Lead-Specialist".
- Hooks: "block-at-submit" (PreToolUse on `git commit` requiring a tests-passed marker) over "block-at-write" which confuses the agent mid-plan.

**S16.
Mitchell Hashimoto, "My AI Adoption Journey"** — 2026-02-05 — https://mitchellh.com/writing/my-ai-adoption-journey [READ]
- "Harness engineering": "anytime you find an agent makes a mistake, you take the time to engineer a solution".
  Two forms:
  AGENTS.md lines ("Each line in that file is based on a bad agent behavior,
  and it almost completely resolved them all") and programmed tools (screenshot scripts, filtered test runners) announced in AGENTS.md.
- "If you give an agent a way to verify its work, it more often than not fixes its own mistakes and prevents regressions."
- Separate planning and execution sessions; know when not to use an agent.

**S17.
HumanLayer (Kyle), "Writing a good CLAUDE.md"** — 2025-11-25 — https://www.humanlayer.dev/blog/writing-a-good-claude-md [READ]
- Instruction budget: frontier models follow "~150-200 instructions with reasonable consistency";
  Claude Code system prompt already ~50;
  more instructions -> all ignored more uniformly.
- Claude Code wraps CLAUDE.md with "may or may not be relevant", so non-universal content gets skipped.
- Progressive disclosure into `agent_docs/*.md` with descriptive names;
  prefer `file:line` pointers over snippets (stale).
- "Never send an LLM to do a linter's job"; don't auto-generate with /init.

**S18.
Dex Horthy (HumanLayer), "Advanced Context Engineering for Coding Agents"** — 2025-08-29 — https://humanlayer.dev/blog/advanced-context-engineering [READ]
- Research -> Plan -> Implement with "frequent intentional compaction", context kept ~40–60%.
- Leverage: "a bad line of a plan could lead to hundreds of bad lines of code" — review research and plans, not code.
- Subagents are for context control, not role-play.
  Reported BAML (300k LOC Rust) wins and an admitted parquet-java failure.
- [SNIPPET] Later evolved into a 7-stage "CRISPY" workflow, research context deliberately hides the ticket (ZenML case study https://www.zenml.io/llmops-database/evolving-ai-coding-agent-workflows-from-research-plan-implement-to-crispy).

**S19. diet103 (dev.to / Reddit), "Claude Code is a beast – tips from 6 months of hardcore use"** — 2025-10-29 — https://dev.to/diet-code103/claude-code-is-a-beast-tips-from-6-months-of-hardcore-use-572n [READ]
- Skills "just sat there like expensive decorations" until a UserPromptSubmit hook + `skill-rules.json` (keywords, intent regex, path and content triggers) injected reminders.
- 1,500-line skills "were defeating the whole purpose";
  refactored to <500-line main + resource files (self-reported 40–60% token savings).
- Dev-docs system (plan / context / tasks files) against drift;
  Stop hook runs builds on touched repos — "not had a single instance where Claude has left errors".
- A Prettier hook was removed after it burned context (160k tokens in three rounds).

**S20.
Scott Spence, "Measuring Claude Code Skill Activation With Sandboxed Evals"** — 2026-02-08 — https://scottspence.com/posts/measuring-claude-code-skill-activation-with-sandboxed-evals [READ]
- Sonnet 4.5, 22 prompts x 5 hook configs, Daytona sandboxes.
  No hook: 55%/50% activation;
  simple instruction hook: 59%/50%;
  forced-eval hook: 100%/100%;
  LLM pre-classifier: 100%/100%;
  native prompt-type hook: no gain.
- Harder 24-prompt set: forced-eval 75% overall, 0 false positives; llm-eval 67%, 4 false positives.
- Baseline activation ~100% with explicit keywords, 20–40% generic phrasing, ~0% indirect/conceptual.
  "When skills were activated, the correct one was always selected" — the problem is activation, not selection.
  Cost $5.59 for ~250 runs.
- Earlier post: https://scottspence.com/posts/how-to-make-claude-code-skills-activate-reliably [SNIPPET: forced-eval 84% vs 20% simple hook in an earlier run].

**S21.
Vercel (Jude Gao), "AGENTS.md outperforms skills in our agent evals"** — 2026-01-27 — https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals [READ]
- Next.js 16 APIs absent from training data.
  Baseline 53%;
  skill (default) 53% — skill never invoked in 56% of cases;
  skill + explicit "use it" instructions 79% (trigger 95%+);
  compressed 8KB AGENTS.md docs index 100%.
- Wording swings: "You MUST invoke the skill" made the agent anchor on docs and miss project context;
  "Explore project first, then invoke skill" did better.
- Passive context wins: "No decision point", always available, no sequencing.
  Skills still suit "vertical, user-triggered workflows like upgrades or migrations".
  "Compress aggressively" — an index pointing to files works as well as full docs.

**S22.
CircleCI (Jacob Schmitt), "AGENTS.md vs skills"** — 2026-08-11 — https://circleci.com/blog/agents-md-vs-skills/ [READ]
- AGENTS.md for small stable always-relevant guidance;
  skills for large situational/procedural guidance;
  most teams use both.
- Recommends an eval loop (fixed tasks, runner, assertion, checker, multiple runs, pass rates before/after) run in CI so config or model changes that reduce adherence fail the build.

**S23.
Kent Beck, "Augmented Coding:
Beyond the Vibes" and "Taming the Genie: 'Like Kent Beck'"** — newsletter.kentbeck.com [SNIPPET]
- Augmented coding = caring about code, complexity, tests and coverage;
  he intrudes on design and stops the genie "coding ahead";
  spike -> design doc -> TDD -> tidy.
  A reader reports AI "simply ignored my instructions to use a TDD cycle".
  Persona prompting improved test style/naming but not structural decisions.

**S24.
Harper Reed, "My LLM codegen workflow atm"** — 2025-02-16 — https://harper.blog/2025/02/16/my-llm-codegen-workflow-atm/ [SNIPPET]
- Brainstorm spec -> plan (prompt_plan.md, todo.md) -> execute.
  The pre-skills ancestor of the brainstorm/plan/execute skill chain.

**S25. Geoffrey Huntley, Ralph loop** [SNIPPET]
- Repeated agent runs against specs + implementation plan with fresh context per iteration (Latent Space wiki https://latent.space/wiki/geoffrey-huntley/;
  Ralph Playbook https://claytonfarr.github.io/ralph-playbook).
  Rich Tabor (https://www.richtabor.com/ralph) packages it as three skills: create-prd, create-prd-json, ralph.
  Anthropic shipped a Ralph Wiggum plugin with Stop hooks (Dec 2025).

**S26.
Steve Yegge, Beads** — https://steve-yegge.medium.com/introducing-beads-a-coding-agent-memory-system-637d7d92514a, https://github.com/steveyegge/beads [SNIPPET]
- Repo-local, git-backed issue tracker as agent memory;
  Thoughtworks Radar "Trial" Nov 2026 with a warning it has grown heavy.
  Relevant as the "agent work tracking/memory" skill category;
  a Beads skill is reported to make the tool usable (S30).

**S27.
Amp (Thorsten Ball et al.)** — https://ampcode.com/news/agent-skills [SNIPPET];
podcast ep. 10 (Feb 2026) [SNIPPET]
- Skills lazily load instructions for local tools;
  `.agents/skills/` default plus `.claude/skills/`;
  team has ~15 skills in the Amp repo;
  shipping a view of which skills a team uses;
  user-invokable skills post.
  (Primary pages not fetched;
  one URL 404'd.)

### 1.2 Critiques and discussions

**S28.
HN thread on Addy Osmani's "Agent Skills"** — item 48015397 (~May 2026) — https://news.ycombinator.com/item?id=48015397 [READ, first 100k chars]
- Reliability: "The slot machine can drop any hard requirement";
  skills activate only "When _the LLM decides that the situation calls for it_".
- Safety: "a really bad idea to use this mechanism to enforce safety rules" — sandbox instead.
- Bloat: top skills 511–805 lines, "no sensible human will read these files";
  Superpowers "burning more tokens than vanilla";
  one-line "plan and ask questions" gets "basically the same result";
  Superpowers helps on >30-min tasks but "gets in the way" on simple ones.
- Evidence: setups "so rarely A/B tested".
  Staleness: "useless in a year as they might be deeply integrated into the next wave of models".
- Scripts: "a process that could've been a script" shouldn't be an LLM instruction;
  skills for "the squishy bits", scripts for deterministic parts.
- Positive: short skills ("a couple of paragraphs at most");
  tool-teaching skills;
  "review skills + grafana skills ... pretty solid".

**S29.
HN, "My Agent Skill for Test-Driven Development" (Jason Swett)** — item 48398925 (~spring 2026), 251 points — https://news.ycombinator.com/item?id=48398925 [READ]
- Skeptics: models already know TDD;
  cited arXiv 2602.07900 summary "Encouraging tests cost +19.8% output tokens for 0% gain" and imposed TDD increased regressions.
- Supporters: models "know" a practice without doing it;
  value is steering.
  Enforcement via hooks + separate validation agent, or separate red/green subagents.
- "dluxem": TDD belongs in AGENTS.md, not a skill. Agent-written tests can be superficial.

**S30.
HN, SkillsBench discussion** — item 47040430 (~Feb 2026) — https://news.ycombinator.com/item?id=47040430 [READ]
- Paper (arXiv 2602.12670) as discussed: self-generated skills ≈ −1.3pp;
  curated +16.2pp;
  software engineering only +4.5pp vs healthcare +51.9pp;
  "2-3 focused skills outperform comprehensive docs".
- Practitioners: write skills after solving a problem (attempt -> observe -> codify), not before;
  "Claude is effectively telling itself information that it already knows!";
  niche/new libraries benefit most (Opus 4.6 "produces utter garbage" with an obscure UI library without one);
  agent-generated "best practices" docs spread bad patterns.

**S31.
HN Ask: "How do you know if AI agents will choose your tool?"** — item 47137855 — https://news.ycombinator.com/item?id=47137855 [READ, one comment subtree]
- Per-task scoping: give each agent only 3–5 relevant skills;
  selection degrades sharply past ~15–20 tools (commenter's own testing);
  order matters;
  rotate context at ~60–70% with a structured handover.

**S32.
Tech Bytes (Dillip Chowdary), on Philipp Dubach's "I Just Deleted All My Agent Skills"** — 2026-11-08 — https://techbytes.app/posts/i-just-deleted-all-my-agent-skills/ [READ, secondary];
Dubach's post dated 2026-11-07 (https://philippdubach.com/) [SNIPPET]
- Cites SWE-Skills-Bench (arXiv 2603.15401): 92/98 public skills no significant effect, 76.6% -> 76.9%;
  web-dev benchmark: public skills lowered pass rates and raised tokens 72–394%;
  audit: ~¼ of 31,132 public skills had a vulnerability;
  SkillsBench curated 33.9% -> 50.5%.
- Boundary he draws: skills that repeat public docs can go;
  team-specific processes and domain rules still need explicit instruction because "foundational models cannot infer an individual team's private engineering processes."
- [SNIPPET] SWE-Skills-Bench abstract: helpful skills supply procedures the agent would otherwise omit;
  harmful ones anchor the agent on their templates and override the task's explicit instructions.

**S33.
The Nuanced Perspective (Movva, Reganti, Badam), "Agent Skills Work But The Research Shows Most Teams Are Building Them Wrong"** — 2026-04-11 — https://thenuancedperspective.substack.com/p/agent-skills-work-but-the-research [READ]
- Practitioner synthesis of papers: build from real execution, keep focused, "treat descriptions as routing logic" (rewrite description first on misfire), hierarchical libraries + dormant index at scale, audit before installing, evaluate with/without and retire skills that no longer help.

**S34.
Antoine Buteau, "Agent Skills Are the New Supply Chain"** — 2026-05-30 — https://www.antoinebuteau.com/agent-skills-are-the-new-supply-chain/ [READ]
- "A bad skill is not a bad answer." Skills need review, tests, versioning, ownership, retirement;
  trust tiers separating metadata visibility / reading / supervised exec / autonomous exec;
  grade by end state not by reasoning.

**S35.
Snyk, "ToxicSkills"** — ~2026-02 — https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ [SNIPPET]
- 3,984 skills from ClawHub and skills.sh: 13.4% critical issue, 36.8% any issue, 76 confirmed malicious payloads.
  Vendor study.

**S36.
Thoughtworks Technology Radar Vol. 35, "Agent Skills" (Trial)** — 2026-04-15 — https://www.thoughtworks.com/es/radar/techniques/agent-skills [READ]
- Trial ring;
  reduces instruction bloat;
  CLI-plus-skill making teams cautious about defaulting to MCP;
  marketplaces emerging;
  effectiveness evaluation in progress;
  third-party skills = supply-chain risk.

**S37.
Addy Osmani, "Agentic Skill Decay"** — 2026-08-31 — https://addyosmani.com/blog/agentic-skill-decay/ [READ]
- About human skill decay, not SKILL.md.
  Relevant for teaching/learning skills: persist lessons in lint rules, tests, types, lessons.md since compaction loses chat memory.
  "Verification is the floor and imagination is the ceiling."

**S38.
The Decoder, "Agent skills look great in benchmarks but fall apart under realistic conditions"** — 2026-04-12 — https://the-decoder.com/agent-skills-look-great-in-benchmarks-but-fall-apart-under-realistic-conditions-researchers-find/ [READ, paywalled]
- ~34,000 real-world skills;
  skills "barely help under realistic conditions";
  weaker models do worse with skills.
  Details paywalled.

### 1.3 Collections, marketplaces and statistics

**S39. skills.sh all-time leaderboard (snapshot 2026-12-07)** — https://skills.sh/ [READ]
- find-skills (vercel-labs) 4.7M;
  agent-browser 1.9M;
  design-mobile-apps 1.9M;
  HeyGen hyperframes family ~1–1.9M;
  reddit-automation 1.7M;
  **mattpocock grill-me 1.7M, grill-with-docs 1.4M**, +5 more Pocock skills in ranks 11–15 (owner total 7.8M);
  frontend-design (anthropics) 1.2M;
  ui-taste 1.2M;
  **prototype 1.2M, triage 1.2M, domain-modeling 1.1M, codebase-design 1.0M, teach 1.0M, diagnosing-bugs 1.0M, code-review 984K** (all mattpocock);
  remotion-best-practices 1.0M.
- Reading: among engineering-workflow skills, Matt Pocock's alignment/design/diagnosis set dominates installs;
  browser automation and frontend taste are the other engineering-adjacent leaders.

**S40.
Linkly AI, "State of AI Agent Skills:
November 2026"** — 2026-11-26 — https://linkly.ai/blog/state-of-ai-agent-skills-2026-11 [READ];
most-installed list https://linkly.ai/skills/most-installed [READ]
- >10,000 skills tracked;
  skills.sh installs doubled since mid-August;
  9.5M weekly installs across top 600.
- obra/superpowers top skill 442k installs, repo ~326k stars;
  seven other "superpowers"-named lookalike repos take ~1 in 5 weekly installs of the top 600 (lookalike/supply-chain concern).
- Matt Pocock holds 16 Best-100 places;
  Microsoft azure-skills 28.
  Top three Best-100: agent-browser, find-skills, frontend-design. code-review climbed 99th -> 20th.
- 8 of the 15 biggest install gainers had <50 GitHub stars: "install counts alone are a weak signal".
  Cloudflare security-audit skill gained most stars (~29k in the month);
  three of top-ten star gainers are AI design-quality skills (impeccable, hallmark, taste-skill). skill-creator was the most discussed in one week.
- Many top cross-registry entries are Chinese consumer/business skills (dev-god, multi-search-engine...) — ClawHub/SkillHub counts are not comparable.

**S41.
Cloudflare security-audit-skill** — described by https://redreamality.com/blog/cloudflare-security-audit-skill-for-coding-agents/ (2026-09-23) [READ, secondary];
stars [SNIPPET] ~72k by mid-Nov 2026
- Six phases: recon (architecture.md, coverage-ledger.json) -> coverage-led hunting by isolated hunters -> fresh verifier tries to disprove each candidate -> schema-checked findings.json -> independent re-verification -> reports generated from records.
- "The agent that finds an issue never approves it";
  zero-dependency Node validators enforce schema;
  verdicts confirmed / needs_validation / rejected (keeps disproof);
  "defense-in-depth gaps are not vulnerabilities";
  guidance mode by default so a casual question doesn't trigger a full audit;
  attack-class guidance loaded by target type.
  Exemplar of a skill as a verifiable process with on-disk contracts.

**S42. Trail of Bits skills** — https://github.com/trailofbits/skills [SNIPPET]
- Security-focused marketplace (c-review with parallel workers and SARIF, differential-review using git history, insecure-defaults, rust-review, CodeQL/Semgrep). ~78–85 skills.
  One skill flagged high-risk by a skills.sh audit.

**S43. Sentry skills (getsentry/skills)** [SNIPPET]
- find-bugs (5 phases: full diff, attack surface, security checklist, verify findings, coverage audit), code-review, commit (conventional commits, "never commit directly without it"), security-review.

**S44. anthropics/skills README** — https://raw.githubusercontent.com/anthropics/skills/main/README.md [READ]
- Categories:
  Creative & Design, Development & Technical (webapp testing, MCP server generation), Enterprise & Communication, Document skills;
  spec + template.
  "Demonstration and education."

**S45.
Tessl skill review rubric** — https://tessl.io/registry/tessl/default-skill-review/files/skills/skill-reviewer/references/rubrics/description.json [READ];
https://docs.tessl.io/improving-your-skills/reviewing-skills [READ]
- Description rubric (1–5, weighted):
  Specificity 0.20, Trigger term quality 0.30, Completeness (what + when) 0.35, Distinctiveness/conflict risk 0.15.
  Missing "Use when..." caps Completeness at 3;
  first/second person −1 Specificity;
  don't reward verbosity.
- Content rubric dimensions:
  Conciseness, Actionability, Workflow clarity, Progressive disclosure.
  Review "does not run the skill against any task" — separate eval needed.
  [SNIPPET] superpowers verification-before-completion scored 96%;
  systematic-debugging dinged for a description that doesn't say what it does (note: conflicts with obra's "when only" rule — see tension T1).

**S46.
Awesome lists** — ComposioHQ/awesome-claude-skills, travisvn/awesome-claude-skills, BehiSecc/awesome-claude-skills [SNIPPET];
mostly document/creative/integration skills;
engineering entries are framework packs (jeffallan 65 full-stack skills, hashicorp Terraform skills).

**S47.
Composio dev.to, "10 Claude Skills that actually changed how I work"** — https://dev.to/composiodev/10-claude-skills-that-actually-changed-how-i-work-2b58 [SNIPPET]
- Superpowers' brainstorm/write-plan/execute-plan "turn Claude into a proper dev workflow";
  Beads skill made an alpha tool usable;
  "a skill that never triggers is worthless."

---

## 2. Practitioner principles for good skills

Strength = how many independent practitioner sources state it (++ = 4+, + = 2–3, ~ = 1 or contested).

1. **Encode only what the model would not do by default.** (++:
   S13 "don't state the obvious", S30, S32, S28, S8 RED phase)
   A skill earns its place by changing behaviour away from defaults: team-private process, new library versions, niche tools, house conventions, known gotchas.
   Generic best-practice essays the model already knows add tokens for ~0 gain (S29, S32).
2. **Write it from an observed failure, not in advance.** (++:
   S8 "NO SKILL WITHOUT A FAILING TEST FIRST", S16 each line from a bad behaviour, S30 attempt -> observe -> codify, S33, S15 start small)
   Self-generated-up-front skills don't help (S30/S33).
   Mine real sessions;
   keep a Gotchas section that grows (S13).
3. **The description is routing logic for the model: triggers, not a summary.** (++:
   S7, S8, S13, S33, S45, S20)
   Use "Use when..." with the words users and errors actually contain;
   activation without keyword match is 20–40% generic, ~0% conceptual (S20).
   Obra: describing the workflow lets the agent "wing it" without reading the body (S7).
   Make it distinct from neighbours (S45).
4. **Assume it might not trigger; engineer for it.** (++: S6, S19, S20, S21, S28, S47)
   Measured: default activation ~50–55% (S20), skill never invoked in 56% of Vercel cases (S21).
   Fixes: forced-eval UserPromptSubmit hook (S20), keyword rule files (S19), SessionStart bootstrap (S4), explicit pointer from AGENTS.md (S21), user-invoked commands for anything that must happen (S11, S21), keep total description text under the harness budget (S6), log usage to spot undertriggering (S13).
5. **Put always-relevant knowledge in AGENTS.md;
   skills for situational or procedural work.** (+:
   S21, S22, S17, S29)
   Passive context has "no decision point" (S21). Compressed index -> files beats full docs.
6. **Process with exit criteria and evidence, not prose.** (++: S12, S9, S16, S41, S19)
   Steps, checkpoints, required evidence (test output, logs), a defined done.
   "Verify before declaring success" (S9);
   give the agent a way to verify (S16).
7. **Move deterministic work into scripts, validators and hooks.** (++:
   S1 validators, S13 helper scripts, S17 "never send an LLM to do a linter's job", S28 "could've been a script", S41 schema validators, S15 block-at-submit, S19 build-check Stop hook)
   Prose for "the squishy bits", code for the rest.
   Enforce critical rules at a gate (commit hook, Stop hook), not by instruction alone;
   don't block mid-write (S15).
8. **Small, focused, composable;
   progressive disclosure.** (++:
   S11, S12, S19, S30 "2-3 focused skills", S33, S28 "a couple of paragraphs", S8)
   Main file short (<500 lines widely cited;
   S19), heavy reference in linked files, one excellent example (S8).
   Router skills point to focused skills (S11 ask-matt, S12 using-agent-skills).
9. **Counter rationalization explicitly for discipline skills.** (+: S8, S12; S4 persuasion)
   Rationalization tables / red flags written from observed excuses.
   Contested: heavy "MUST" wording can cause anchoring (S21) and annoyance (S10 #2530), and over-railroading reduces adaptability (S13 "avoid railroading").
10. **Match process weight to task size.** (+:
    S10 7.0 "steps aside more", S28 "gets in the way on simple ones", S18 slides, S41 guidance mode by default)
    Interview/brainstorm skills that ask too much on small tasks get rejected by users.
11. **Separate the doer from the checker.** (+:
    S7 two-stage review, S11 code-review two axes with subagents, S41 "the agent that finds an issue never approves it", S29 separate red/green agents, S12 doubt-driven-development)
12. **Test skills like code: pressure scenarios, A/B with and without, evals in CI, retire what stops helping.** (++:
    S4, S8, S20, S21, S22, S33, S34;
    S28 "rarely A/B tested")
    Grade the end state, not the reasoning (S34).
    Re-tune when models change (S10);
    expect staleness (S14, S28).
13. **Make skills portable and configurable per environment.** (+:
    S13 setup config, S11 setup-matt-pocock-skills per repo, S1 cross-harness, S27 `.agents/skills`)
14. **Keep the library small and curated;
    fewer skills in view at once.** (+:
    S6 budget, S31 3–5 per agent, S33 hierarchical/dormant index, S13 redundancy risk, S28 clutter)
15. **Treat third-party skills as a supply chain.** (++:
    S35, S34, S36, S40 lookalikes, S32 ~¼ vulnerable, S42 flagged skill)
    Read before installing, pin, prefer known authors;
    don't rely on skills to enforce safety (S28) — sandbox.

### Tensions to be aware of
- **T1.
  Description: "when only" vs "what + when".** obra (S7, S8) says never summarize what the skill does;
  Tessl's rubric (S45) and Anthropic's own guidance ask for both what and when.
  Practical middle: say what *kind* of task it covers and when, never the steps.
- **T2.
  Forceful wording.** Rationalization tables/MUST (S4, S8, S12) vs anchoring and annoyance (S21, S10) and "avoid railroading" (S13).
- **T3. Skill vs AGENTS.md** for widely-applicable discipline like TDD (S29, S21).
- **T4.
  Do skills help at all?** Benchmarks summarized by practitioners show small or no effect for public generic SWE skills (S32, S38) and gains for curated, domain-specific ones (S30, S33).
  Software engineering gains are smallest because the model already knows the domain — so personal *way-of-working* skills must encode things the model does not do by default (team process, decision rights, verification gates) to earn their tokens.

---

## 3. Taxonomy of skill types valuable in engineering work

Recommendation strength: ●●● strongly and widely recommended (multiple independent sources + install signal), ●● recommended by several, ● mentioned/niche.
"Evidence" lists sources.

| # | Type | What it does | Strength | Evidence |
|---|---|---|---|---|
| 1 | **Alignment / requirements interview** (grill-me, brainstorming, interview-me) | Drag intent out of the user before building | ●●● | S11 (grill-me 1.7M, grill-with-docs 1.4M installs, S39), S9, S12, S24, S18. Caveat: question fatigue (S10) |
| 2 | **Spec / design doc / ADR / domain glossary** | Write down the agreed design and shared vocabulary | ●●● | S11 (to-spec, domain-modeling 1.1M, glossary "coolest technique"), S12, S16 spec.md, S18, S24, S25 |
| 3 | **Planning / task breakdown** | Plan with small verifiable tasks, tickets with dependencies | ●●● | S9 writing-plans, S11 to-tickets/wayfinder, S12, S18 ("highest leverage"), S24, S25 |
| 4 | **Plan execution / orchestration of subagents** | Execute a plan, per-task subagents, parallel lanes | ●● | S9 subagent-driven-development, executing-plans, dispatching-parallel-agents; S11 implement-spec; S31; S15 (prefers clones over specialists) |
| 5 | **TDD / red-green-refactor** | Test-first in vertical slices | ●● (contested) | S9, S11, S12, S23, S29 (251-pt HN thread, split opinions; some say belongs in AGENTS.md) |
| 6 | **Systematic debugging / bug diagnosis** | Reproduce, find root cause, regression test | ●●● | S9 systematic-debugging, S11 diagnosing-bugs (1.0M), S12, S13 runbooks, S43 find-bugs |
| 7 | **Verification-before-completion / product verification** | Prove it works with evidence before "done"; drive the real app | ●●● | S9, S13 ("Product Verification" category), S16 ("give an agent a way to verify"), S12, S19 Stop hook, S45 (96% score) |
| 8 | **Browser / UI testing & automation** | Drive a browser to check behaviour | ●●● (installs) | S39/S40 agent-browser #1–2; S12 browser-testing-with-devtools; S14/S15 Playwright skill; S44 webapp testing |
| 9 | **Code review (giving)** | Review a diff on axes, severity labels, subagents | ●●● | S11 code-review (984K), S40 (rose 99th->20th), S9, S12, S13, S43, S28 "review skills ... solid" |
| 10 | **Receiving review / acting on feedback** | Evaluate and address review comments | ● | S9 receiving-code-review |
| 11 | **Security review / audit** | Structured vuln hunting with verification | ●●● | S41 Cloudflare (~72k stars, top star gainer), S42 Trail of Bits, S43, S12 |
| 12 | **Architecture / codebase design improvement** | Find deepening/refactoring opportunities | ●● | S11 improve-codebase-architecture (1.35M), codebase-design (1.0M); S12 code-simplification; S23 tidy first |
| 13 | **Git workflow: worktrees, commits, finishing a branch, PR body** | Isolated branches, commit conventions, PR shape | ●● | S9 using-git-worktrees, finishing-a-development-branch; S11 pr; S43 commit; S12 git-workflow |
| 14 | **CI/CD, deploy, PR babysitting** | Watch CI, fix failures, deploy, cherry-pick | ●● | S13 (babysit-pr, deploy, cherry-pick-prod); S12 ci-cd, shipping-and-launch |
| 15 | **Incident / on-call runbooks, log & metrics investigation** | Symptom -> multi-tool investigation -> report | ●● | S13 Runbooks + Data Fetching (grafana); S28 grafana skills "solid" |
| 16 | **Library / API / internal-tool reference** (esp. new versions, private CLIs) | Teach correct use of a lib/CLI the model lacks | ●●● (best measured case) | S3 Starlette, S13 category 1, S14, S21 (but passive AGENTS.md beat it), S30 niche libs, S1 |
| 17 | **Scaffolding / templates** | Generate boilerplate for a codebase's patterns | ● | S13 (new-migration, new-workflow) |
| 18 | **Migrations / dependency upgrades / deprecations** | Vertical, user-triggered upgrade workflows | ●● | S21 (named as the case skills suit), S13 dependency-management, S12 deprecation-and-migration |
| 19 | **Frontend design / UI taste** | Steer away from generic AI-looking UI | ●●● (installs) | S39/S40 frontend-design, ui-taste, impeccable/hallmark/taste-skill star surge |
| 20 | **Performance, accessibility, observability** | Measured optimization, WCAG, instrumentation | ● | S12 only |
| 21 | **Context management: handoff, compaction, session memory/recall** | Carry state across sessions; rotate context | ●● | S11 handoff, S18 intentional compaction, S19 dev-docs, S31 rotation at 60–70%, S26 Beads, S4 remembering-conversations |
| 22 | **Issue triage / ticket work** | Move issues through states, label, file | ●● | S11 triage (1.2M), S16 scripted triage, S26 Beads |
| 23 | **Research / prototype / spike** | Answer a question against primary sources or a throwaway prototype | ●● | S11 research, prototype (1.2M); S23 spike-first; S16 overnight research agents |
| 24 | **Meta: writing/testing skills, finding skills, retro / harness improvement** | Create/evaluate skills; turn mistakes into harness fixes | ●●● | S8 writing-skills, S40 skill-creator most discussed, S39 find-skills #1 (4.7M), S11 retro, writing-for-agents, S16 harness engineering |
| 25 | **Router / using-skills bootstrap** | Pick the right skill for the situation | ●● | S9 using-superpowers, S11 ask-matt, S12 using-agent-skills |
| 26 | **Session safety modes / guardrails** | On-demand hooks (/careful, /freeze) | ● | S13 |
| 27 | **Teaching / explaining to the human** | Teach concepts, re-explain plainly, combat skill decay | ●● | S11 teach (1.0M), wait-what; S37 |
| 28 | **Writing for humans (PR descriptions, docs, release notes) / anti-slop** | Human-facing prose quality | ● | S11 pr; S40 humanizer in top lists; S12 documentation-and-adrs |
| 29 | **Decision escalation to humans** | Turn a decision you can't make into a questionnaire / human-only steps wizard | ● | S11 to-questionnaire, wizard |

### Observations on the taxonomy
- The **three most-cited clusters** across practitioner methodologies (Superpowers, Pocock, Osmani, HumanLayer, Reed, Huntley) are the same chain:
  *align -> spec/plan -> execute in small verified slices -> review -> finish*.
  Every serious collection ships it.
- The **most installed engineering skills** (skills.sh, 2026-12) are Pocock's alignment/design/diagnosis set, browser automation, frontend design taste, and code review;
  security audit leads on GitHub stars.
- **What Anthropic's own team uses most** (S13) is weighted differently from public collections: verification drivers, data/monitoring queries, runbooks, CI/deploy babysitting, internal library references, infra ops — i.e. skills bound to *their environment*.
  Public collections under-represent these because they're team-specific;
  benchmarks (S30, S32) suggest exactly these environment-specific skills are where the gains are.
- **Under-represented in public collections** relative to engineering need: incident response/on-call, dependency upgrades and migrations, release notes/changelogs, performance work, observability, data/log querying, CI failure fixing.
  Present mostly as Anthropic-internal categories (S13) or single entries in Osmani's set (S12).

---

## 4. Failure modes reported and fixes people found

| Failure | Evidence | Fixes reported |
|---|---|---|
| Skill never triggers | S19, S20 (~50% baseline), S21 (56% never invoked), S47 | Forced-eval hook (S20: 100% on standard set), keyword rule files (S19), SessionStart bootstrap (S4), AGENTS.md pointer with explore-first wording (S21), user-invoked commands, usage logging (S13), trigger-word-rich descriptions (S20, S45) |
| Skill silently invisible (description budget) | S6 | Raise `SLASH_COMMAND_TOOL_CHAR_BUDGET`; shorten descriptions; merge rarely-used skills |
| Agent "wings it" from the description | S7 | Description = triggers only, no workflow summary |
| Too long / bloat / token cost | S19 (1,500 lines), S28 (511–805 lines, "burning more tokens than vanilla"), S32 (+72–394% tokens) | <500-line main + references (S19), focused 2–3 module skills (S30), few skills in view (S31), compress to an index (S21) |
| Over-process on small tasks; annoying interviews | S10 (#2530), S28 | Scale process to task size; step aside when user knows what they want (S10); guidance mode default (S41) |
| Anchoring on skill templates / MUST wording | S21, S32 (SWE-Skills-Bench: harmful skills override task instructions) | Explore-first wording (S21); avoid railroading (S13) |
| Stale skills (tools/models change) | S14, S28, S10, S33 | Agent-maintained skills (S14), re-tune per model (S10), evals in CI (S22), retire (S33) |
| Conflicting / redundant skills, wrong selection | S13, S31, S45, S33 | Distinct triggers (S45), curated marketplace (S13), hierarchical index (S33) |
| Rule dropped under pressure / rationalization | S4, S8, S12, S28 | Rationalization tables + red flags (S8, S12); gate in hooks not prose (S15, S19, S29); sandbox for safety (S28) |
| Skills created up front by the model don't help | S30, S33, S34 | Distill from real sessions with human correction (S30, S33) |
| Malicious / vulnerable third-party skills | S35, S32, S34, S40 lookalikes | Read before install, pin versions, trust tiers, audits (S34, S35) |
| No feedback on whether a skill helps | S9 ("don't provide any feedback to creators"), S28 ("rarely A/B tested") | With/without evals (S22, S33), pressure tests (S8), usage logging (S13) |

---

## 5. Rubric-relevant criteria suggested by this lane

Candidate rubric dimensions the practitioner evidence supports (for merging with the other agents' rubric):
1. **Earns its tokens**: content the model would not do by default (team-specific, decision rights, new APIs, gotchas);
   no restated common knowledge.
2. **Trigger quality**: "Use when" with natural phrases, error strings, synonyms;
   distinct from neighbours;
   no workflow summary in the description;
   fits a shared description budget.
3. **Activation robustness**: works if not auto-triggered (user-invocable, referenced from AGENTS.md or other skills, or explicitly invoked by a router).
4. **Process with exit criteria**: steps, checkpoints, a defined done, required evidence.
5. **Determinism offloaded**: scripts/validators/hooks for anything mechanical or that must not be skipped.
6. **Size and disclosure**: short main file, references loaded on demand, one excellent example.
7. **Proportionality**: scales effort to task size; doesn't railroad; avoids question fatigue.
8. **Doer/checker separation** where judgement matters (review, verification, audits).
9. **Grounded in observed failures**: gotchas/rationalizations drawn from real sessions;
   has been tested (pressure scenarios or with/without runs).
10. **Portability/configuration**: works across harnesses and environments;
    setup captured, not hard-coded.
11. **Composability**: clear boundaries with neighbour skills; declared dependencies; no conflicts.
12. **Maintenance**: owner, freshness against current models/tools, a way to tell if it still helps, retirement path.
13. **Safety**: doesn't rely on prose for safety;
    scripts reviewed;
    no hidden network/exec surprises.
