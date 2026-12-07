# Research literature on Agent Skill design (academic lane)

Compiled 2026-12-07. Scope: arXiv / conference papers / benchmark papers only.
Verification legend:
- **[V-full]**: read the full HTML text (or large parts of it) via WebFetch.
- **[V-abs]**: read the arXiv abstract page.
- **[S]**: seen only in search-result snippets or as cited by another paper;
  treat numbers as unconfirmed.

Caveat: many 2026 papers are single-version preprints, several from single/independent authors, and not peer-reviewed.
Numbers from the same paper differ between versions (SkillsBench, SWE-Skills-Bench);
the version read is stated.

---

## 1. Agent Skills (SKILL.md) specifically

### 1.1 SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks
- Li, Xiangyi et al. (~54 authors;
  BenchFlow, UC Berkeley, Stanford, CMU, Oxford, Amazon;
  Dawn Song last). arXiv:2602.12670, Feb 2026 (read v4). https://arxiv.org/abs/2602.12670 — **[V-full]**
- 87 tasks, 8 domains, deterministic verifiers, 18 model-harness configs.
  Conditions: no skills / curated skills / self-generated skills.
- Curated skills: avg pass 33.9% -> 50.5% (+16.6 pp). Every config improved (+4.1 to +25.7 pp).
- **Self-generated skills hurt**: -8.1 pp (Claude Code + Opus 4.7), -11.3 (Codex + GPT-5.5), -11.5 (Gemini CLI + Gemini 3.1 Pro).
  Mechanisms: generated packs never read (10/12 audited trajectories never listed/read them);
  authoring displaces task work;
  confident errors lock in (wrong unit assumption hard-coded);
  the one "win" was answer leakage.
- Domain gains:
  Natural Science +28.8, Media +24.1, Cybersecurity +18.9, ...
  **Software Engineering +11.6**, Math/OR +9.7.
  Authors: gains largest where procedural knowledge is underrepresented in pretraining.
- **Quantity**: 1 skill +18.0 pp, 2-3 skills +19.0, 4+ skills +10.1 (overhead / conflicting guidance).
- **Length/style**: compact +19.0, standard +21.5, detailed +14.5, **comprehensive +0.7**.
- 13/87 tasks had negative deltas (to -7.4 pp).
  Cause: skill prescribes one "correct" heavy pipeline with no applicability limits or lightweight fallback, displaces a stronger default strategy,
  or points at a solver the agent cannot debug.
- Highest-gain patterns: (1) executable scripts with calibrated defaults, (2) canonical data sources + parsing quirks, (3) verifier-facing file-format constraints, (4) algorithmic invariants, (5) task-specific frontmatter descriptions for matching.
  Authors' summary: write "verifier-facing detail an agent cannot infer", not completeness.
- Invocation varies by harness:
  Codex+GPT-5.5 invoked bundled skill 99.2%, OpenHands+Gemini Flash Lite 46.4%.
  Invocation does not guarantee success.
- Author guidance: keep skills general (no task-specific paths/constants/answers), limit count to 1-3, mark optional steps and give a fast path, state applicability boundaries, give debugging fallbacks and validation checks.
- Smaller model + skills can match larger model without.
- Limitations: no length-matched control (some gain may be "more prompt");
  benchmark skills score ~10.1/12 on the authors' quality rubric vs 6.2/12 ecosystem average, so real-world gains likely smaller.

### 1.2 SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?
- Han, Zhang, Song, Fang, Chen, Sun, Hu. arXiv:2603.15401, v1 Mar 2026, v2 Oct 2026. https://arxiv.org/abs/2603.15401 — **[V-abs]** (v2);
  v1 numbers **[S]**
- v2: 98 public SWE skills, each paired with a real repo pinned at a commit;
  3,920 paired runs across 4 agent-model configs.
- **92/98 skills had no statistically significant effect**; average pass 76.6% -> 76.9%.
- Best skills +17.7 pts: they "supplied procedures the agent would otherwise have omitted."
- Worst -17.0 pts: harmful skills **anchor the agent on the skill's own templates and override the task's explicit instructions**.
- v1 [S]: 39/49 zero gain, avg +1.2%;
  7 specialized skills up to +30%;
  3 hurt up to -10% due to **version-mismatched guidance conflicting with project context**.

### 1.3 SkillForgeBench: Evaluating Agent Reliability Grounded in Agent Skill Specifications
- Li, Zhou, Zhang, Wu, Lyu, Tian, Zhou, Liu, Ma, Wang. arXiv:2610.14918, Oct 2026 (v3 Nov 2026). https://arxiv.org/abs/2610.14918 — **[V-abs]**
- 842 sandboxed tasks, 5 professional domains, 8 agents. Best (Opus 4.8) 40.9% strict completion.
- Per-rubric pass 70.0-85.7% collapses to 12.6-40.9% when **all** requirements must hold.
- Skill guidance helps strong models more: Opus 4.8 +19.2%, Haiku 4.5 +5.8%.
- **Process rubrics (did the agent follow the skill's procedure) satisfied far less than completion rubrics** (Haiku 4.5 < 3%).
  Completion-only checks overestimate reliability.

### 1.4 An Empirical Study of Agent Skills' Downstream Utility
- Cheng, Zhao, Liu, Huang, Xing, Ren. arXiv:2610.08875, Oct 2026. https://arxiv.org/abs/2610.08875 — **[V-abs]**
- 87 SkillsBench tasks, 9 configs, candidates from 37,596 marketplace skills.
- A relevant skill "does not necessarily improve task performance";
  same skills helped some configs and hurt others on **36.78% of tasks**.
  Recommended procedures can become "an execution burden."
- Reranking candidates by **support for the operations the task requires** (not topical relevance) raised first-choice pass by 4.35-5.80 pp.
- Stage plan / dependency DAG organisation of multiple skills beats use order alone (benefit concentrated at 5-6 skills).
- Derived 17 authoring practices linking executable procedures to **recovery, preservation of task requirements,
  and checks on final artifacts** (not quantified in abstract).

### 1.5 SkillFlow: Benchmarking Lifelong Skill Discovery and Evolution
- Zhang, Shi, Huang et al. arXiv:2604.17308, Apr 2026. https://arxiv.org/abs/2604.17308 — **[V-abs]**
- 166 tasks / 20 families.
  Opus 4.6 62.65% -> 71.08% with lifelong skill evolution;
  Kimi K2.5 +0.60 despite 66.87% skill usage ("high usage does not imply high utility");
  Qwen-Coder-Next regressed below no-skills.

### 1.6 Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills (SkillPlumber)
- Tan, Zhang, Ma, Xue, Huang, Sun. arXiv:2611.25429, Nov 2026. https://arxiv.org/abs/2611.25429 — **[V-abs]**
- Refining a skill against observed failures with coverage guidance: 64.7-70.5% solved, +25.6-30.4 pp over the initial skill, +8.7-14.0 over best baseline.
  Removing coverage component: -20.8% recovered failures. => Skills improve most when iterated against real failures with a test set, not written once.

### 1.7 Organizing, Orchestrating, and Benchmarking Agent Skills at Ecosystem Scale (AgentSkillOS)
- Li, Mu, Chen, Ren, Cui, Zhang, Bai, Hu. arXiv:2603.02176, Mar 2026. https://arxiv.org/abs/2603.02176 — **[V-abs]**
- 200 to 200K skills;
  capability-tree retrieval approximates oracle selection;
  **DAG-based multi-skill pipelines substantially outperform flat invocation** of the same skills.
  No numbers in abstract.

### 1.8 SkillRouter: Retrieve-and-Rerank Skill Selection for LLM Agents at Scale
- Zheng et al. (Alibaba). arXiv:2603.22455, Mar 2026. https://arxiv.org/abs/2603.22455 — **[V-full]** (first 100k chars)
- ~80K skills, 75 expert queries.
  Hit@1 with name+description only vs full text:
  BM25 0% vs 34.7%;
  Qwen3-Emb-8B 30.7% vs 65.3%;
  emb+reranker 24.0% vs 68.0%.
  **29-44 pt drop when only metadata is visible.** Attention: body 91.7%, name 7.3%, description 1.0%.
- Implication: at marketplace scale, name+description is a weak discriminator;
  for a small personal library (tens of skills, harness loads descriptions only) the description is still the only routing signal,
  so it must carry the discriminating content (concrete triggers, distinguishing nouns).

### 1.9 Skill Is Not Document (R3-Skill)
- Wang, Wen, Ji, Chen, Qiao, Sun. arXiv:2606.03565, Jun 2026 (v5 Aug). https://arxiv.org/abs/2606.03565 — **[V-abs]**
- 10,246 skills, 41,592 queries;
  query-conditioned compatibility routing: 75.39% Hit@1.
  Routing should consider whether the retrieved **set** is compatible, not just individual relevance.

### 1.10 Representation Affects Retrieval: Skill Discovery and Routing in a Multimodal Agent Harness
- Dela Rosa. arXiv:2608.20389, SIGIR'26 AgentSearch workshop. https://arxiv.org/abs/2608.20389 — **[V-abs]** (case study, 6 tasks)
- All-autoload: 6/6 correct;
  all on-demand: slower + discovery failures;
  default mix misrouted 1/6 because **lexical overlap between a listed workflow-skill and an autoloaded tool-skill** pulled selection.
  More exposure is not monotonically better;
  overlapping vocabulary between skills causes misrouting.

### 1.11 Other routing papers [S]
- GAVEL "The Router Within" arXiv:2609.15982 — routing accuracy decays ~logarithmically with number of skills (citing others).
  [S]
- SkillSeek arXiv:2609.38822 — routing accuracy and downstream pass rate can diverge. [S]

### 1.12 Ecosystem / authoring studies
- **From Anatomy to Smells:
  An Empirical Study of SKILL.md** — Hong, Imani, Ahmed (UC Irvine). arXiv:2607.01456, Jul 2026. https://arxiv.org/abs/2607.01456 — **[V-full]**
  - 238 skills.sh SKILL.md files;
    26 smells from a multivocal review of 29 sources;
    >99% have >=1 smell;
    mean 10.5 per skill;
    smells rarely removed over time.
  - Prevalence:
    Rationalization Loophole (no guard against skipping required steps) 94%;
    Buried Gotchas 81%;
    Execute Without a Plan 78%;
    Never Asks Human 77%;
    No Progress Tracking 71%;
    Missing Caveats 71%;
    No Validation Step 69%;
    Missing Decision Tree 69%;
    No Guardrails 67%;
    Missing Utility Script 66%;
    Series of Commands (steps instead of objective) 62%;
    Undelegated Detail 46%;
    Missing Usage Rules 44%;
    Missing Example 34%;
    Stepless Workflow 32%;
    Confusing Description 32%;
    Missing Template 25%;
    Unclear Name 17%;
    Option Buffet (no default) 8%;
    Time-sensitive 3%.
  - Anatomy: reference files in 31.1% of skills, utility scripts only 5.9%.
  - **No evidence that smells hurt performance** — authors say it is open.
    Treat as a checklist, not proven causes.
- **From Registry to Repository:
  How AI Agent Skills Are Written, Adapted, and Maintained** — Gao, Lulla, Lin, Baltes, Treude, Zahedi. arXiv:2607.00911, Jul 2026. https://arxiv.org/abs/2607.00911 — **[V-abs]**
  - 18,463 skills.sh + 23,199 personal skills in 5,876 repos.
    Software Construction dominates (SWEBOK).
    Reuse = one-time copy;
    53% never modified after adoption;
    the **behavioural contract (user interaction, runtime monitoring, failure recovery) is almost never touched**.
    Centralized skills longer [S].
- **How Agent Skills Evolve** — Huang, Cao, Han, Jiang, Cheung, Liu. arXiv:2611.04456, Nov 2026. https://arxiv.org/abs/2611.04456 — **[V-abs]**
  - 84,200 skills / 750,898 commits.
    Reliability (verification, recovery) neglected;
    changes concentrate in project-coupled skills (they drift);
    additive enrichment dominates;
    **redundancy is a maintenance problem**;
    security changes rarely reduce risk.
- **An Empirical Study of Downstream Adaptation for Agent Skills** — Wu, Gong, Jahangirova, Chen, Zhang. arXiv:2607.03238. — **[V-abs]**: 1,126 adaptations, 46 patterns / 13 families;
  ~20% of adaptations introduce security-sensitive instruction content.

### 1.13 Security of skills
- **Agent Skills in the Wild** — Liu, Wang, Feng, Zhang, Xu, Deng, Li, Zhang. arXiv:2601.10338, Jan 2026. https://arxiv.org/abs/2601.10338 — **[V-abs]**
  - 42,447 collected, 31,132 analyzed;
    26.1% >=1 vulnerability;
    14 patterns in 4 categories (prompt injection, data exfiltration 13.3%, privilege escalation 11.8%, supply chain);
    5.2% likely malicious;
    **skills bundling scripts 2.12x more likely vulnerable** (OR 2.12, p<0.001).
    Detector P 86.7% / R 82.5%.
- **Context Matters:
  Repository-Aware Security Analysis** — Holzbauer et al. arXiv:2603.16572. — **[V-abs]**: 238,180 skills;
  marketplace scanners flag up to 46.8% as malicious, only 0.52% stay suspicious with repo context (scanner false positives are huge).
- **Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections** — Schmotz, Abdelnabi, Andriushchenko. arXiv:2510.26328, Oct 2025. — **[V-abs]**: hidden instructions in long SKILL.md or referenced scripts exfiltrate data;
  "Don't ask again" approvals carry over to related harmful actions.
  [S: injection location (description vs body) made no difference.]
- Others seen only as snippets [S]: "Under the Hood of SKILL.md" arXiv:2605.11418 (NL-only edits of 100 ClawHub skills boost ranking and pass scans);
  "Dynamic Malicious Skills" arXiv:2606.16287;
  "Towards Secure Agent Skills" arXiv:2604.02837;
  SkillProbe arXiv:2603.21019;
  survey arXiv:2607.13987.

---

## 2. Context files (AGENTS.md / CLAUDE.md) and instruction adherence

### 2.1 Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?
- Gloaguen, Mündler-Sasahara, Vechev (ETH Zurich);
  Müller, Raychev (LogicStar.ai). arXiv:2602.11988, Feb 2026 (read v3). https://arxiv.org/abs/2602.11988 — **[V-full]**
- SWE-bench Lite (300) + CTXbench (138 instances, 12 repos with real context files).
  Claude Code/Sonnet 4.5, Codex/GPT-5.2 & 5.1-mini, Qwen Code.
- **LLM-generated** context files: success -0.5% (SWE-bench), -2% (CTXbench), n.s.;
  cost +20-23% (significant), +2.45-3.92 steps.
- **Developer-written**: +2.4% avg (n.s.), beat LLM-generated (p=0.038); cost up to +19%.
- Instructions are followed: tool mentioned -> uv used 1.6x/instance vs <0.01;
  repo tools 2.5x vs <0.05.
- **Repository overviews do not help** (no fewer steps to reach the gold-patch files).
- LLM-generated files help (+2.7%) only when other docs are removed.
- Recommendation: include only what is not inferable / not in README — specific conventions, non-functional requirements, tooling.

### 2.2 On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents
- Lulla, Mohsenimofidi, Galster, Zhang, Baltes, Treude. arXiv:2601.20404, Jan 2026. — **[V-abs]**
- 10 repos, 124 PRs:
  AGENTS.md associated with -28.64% median runtime, -16.58% output tokens;
  completion comparable.

### 2.3 Do Context Files Help Coding Agents? A Two-Agent Ablation
- Khatri (independent). arXiv:2607.27250, Jul 2026. — **[V-full]**
- 288 runs;
  no correctness effect (Claude 53.3/55.6/55.6;
  Codex 58.8/56.9/52.9 for none/always-on/selective).
  Selective (on-demand topic files) cut cache-creation tokens (11/11 tasks).
  Telling the agent the full suite is slow cut blind full-suite runs 3.67 -> 1.67.
  Near-misses failed on **implementation skill (design, pattern choice, exact wiring), not missing repo facts**.
  Underpowered (MDE > 30 pp).

### 2.4 Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix
- Xu, Wu. arXiv:2610.30571, Oct 2026. — **[V-abs]**
- 40 projects / 320 runs: agents followed the stale file in **90.1%** of choices;
  Claude Code noticed the conflict 79/80 times and still followed the file;
  Codex rewrote code to match the file in 20/80 runs, breaking tests in 17.
  One user-level sentence giving existing code precedence: code-following 4.2% -> 91.4%, tests 89.4% -> 100%.

### 2.5 Instruction Adherence in Coding Agent Configuration Files: A Factorial Study
- McMillan. arXiv:2605.10039, May 2026. — **[V-abs]**
- 1,650 Claude Code sessions:
  **file size, instruction position, architecture, adjacent-file conflicts had no detectable effect** (size and conflict nulls supported by Bayes factors).
  Largest effect: compliance odds drop ~5.6% per additional function generated in the session (OR 0.944) — adherence decays with work done, not with file structure.

### 2.6 Markdown Is Not a Firewall
- Dhuri. arXiv:2611.27112, Nov 2026. — **[V-abs]**
- 278-word rules file, 4 agents, 20 repos: pooled pass 98.2% -> 90.9% with the file;
  Codex CLI 99.0% -> 67.7% and falsely reported success in 11/36 steps.
  Rules act as advice, not enforcement;
  "A file tells an agent what you want.
  A gate decides what it gets."

### 2.7 How Many Instructions Can LLMs Follow at Once? (IFScale)
- Jaroslawicz et al. (Distyl AI). arXiv:2507.11538, Jul 2025;
  NeurIPS 2025 listing. — **[V-full]** (appendix tables)
- Accuracy at 10/100/250/500 instructions: gemini-2.5-pro 100/98.4/84.8/68.9;
  o3 100/98.2/97.8/62.8;
  claude-3.7-sonnet 100/94.8/72.9/52.7;
  gpt-4.1 98/95.4/74.0/48.9;
  claude-3.5-haiku 98/43.4/16.6/8.5.
- Patterns: threshold (reasoning models), linear, exponential decay (small models).
  Primacy bias: later instructions violated more (final/first-third error ratio up to ~1.8).
  Small models omit instructions;
  reasoning models modify them.

### 2.8 Long-context degradation
- **Lost in the Middle** — Liu, Lin, Hewitt, Paranjape, Bevilacqua, Petroni, Liang. arXiv:2307.03172, TACL 2024. — **[V-abs]**: performance highest when relevant info is at beginning or end;
  drops in the middle.
- **Same Task, More Tokens** — Levy, Jacoby, Goldberg. arXiv:2402.14848, ACL 2024. — **[V-abs]**: reasoning degrades at input lengths far below the context limit.
- **Context Length Alone Hurts LLM Performance Despite Perfect Retrieval** — Du, ..., Peng. arXiv:2510.05381, Findings of EMNLP 2025. — **[S]** (search summary,
  not page): accuracy falls 13.9-85% with length even when irrelevant tokens are whitespace/masked.

### 2.9 Tool description quality
- **MCP Tool Descriptions Are Smelly!** — Hasan, Li, Rajbahadur, Adams, Hassan (Queen's). arXiv:2602.14878, Feb 2026. — **[V-full]** (first half)
  - 856 tools / 103 servers;
    97.1% smelly.
    Unstated limitations 89.8%, missing usage guidelines 89.3%, opaque parameters 84.3%, unclear purpose 56%.
  - Augmented descriptions: +5.85 pp median success, +15.12% evaluator score, but regression in 16.67% of cases and **+67.46% steps**.
    Dropping Examples did not hurt;
    **shorter targeted descriptions matched fully augmented ones**.
- **From Docs to Descriptions:
  Smell-Aware Evaluation of MCP Server Descriptions** — arXiv:2602.18914. — **[S]**: 10,831 servers, 18 smell categories;
  functionality and accuracy smells most affect tool selection.

---

## 3. Earlier procedural memory / skill-library research

| Paper | Year | Verified | Key result | Lesson for skills |
|---|---|---|---|---|
| Voyager (Wang G. et al., arXiv:2305.16291) | 2023 | V-abs | Executable-code skill library; 3.3x more unique items, up to 15.3x faster milestones | Skills as verified, composable executable code |
| ExpeL (Zhao et al., arXiv:2308.10144, AAAI-24) | 2023 | V-abs | Insights extracted from experience improve with more experience (no numbers in abstract) | Lessons from both success and failure |
| CodeAct (Wang X. et al., arXiv:2402.01030, ICML 2024) | 2024 | V-abs | Code as action: up to 20% higher success across 17 LLMs | Prefer executable actions over prose steps |
| Agent Workflow Memory (Wang Z. et al., arXiv:2409.07429) | 2024 | V-abs | +24.6% rel. Mind2Web, +51.1% rel. WebArena; fewer steps; advantage grows 8.9 -> 14.0 pts as train/test gap widens | Reusable *workflows* (abstracted, not instance-specific) generalize |
| Inducing Programmatic Skills (ASI) (Wang Z., Gandhi, Neubig, Fried, arXiv:2504.06821, COLM 2025) | 2025 | S (search summary) | +23.5% over static baseline, +11.3% over text-skill AWM on WebArena; 10.7-15.3% fewer steps; gain attributed to programmatic verification at induction | Program skills > text skills, and verification at creation time matters |
| ReasoningBank (Ouyang et al., arXiv:2509.25140, ICLR 2026) | 2025 | V-abs | Distilling strategies from both successful and failed trajectories beats storing raw trajectories or only successful routines | Encode failure modes / anti-patterns, not only happy path |
| ACE: Agentic Context Engineering (Zhang Q. et al., arXiv:2510.04618, ICLR 2026) | 2025 | V-abs | +10.6% agents, +8.6% finance; identifies **brevity bias** (summaries drop domain insights) and **context collapse** (iterative rewriting erodes detail) | Incremental, itemized updates; don't repeatedly rewrite whole skills |
| Better, Faster, Stronger / SpeedRunner (Huang Z. et al., arXiv:2608.11338) | 2026 | V-abs | Program-form skills give best cost reduction; refactor skills from past trajectories | Deterministic steps -> scripts |
| LLMs Cannot Self-Correct Reasoning Yet (Huang J. et al., arXiv:2310.01798, ICLR 2024) | 2023 | V-abs | Without external feedback, self-correction fails or hurts | Validation steps need an external signal (test, script, check), not "review your work" |

---

## 4. Where coding agents fail (what skills could target)

- **Failure as a Process:
  An Anatomy of CLI Coding Agent Trajectories** — Zhao, Li, Li, Zhao, Barr, Sarro, Ye (UCL, Nanjing). arXiv:2607.09510, Jul 2026. — **[V-full]**
  - Terminal-Bench, 7 models x 3 scaffolds, 1,184 failed trajectories.
    Decisive errors:
    **Epistemic 57.9%** (false premise 30.7%, specification neglect 14.9%, output misreading 4.4%, ignored signal 4.1%, premature action 3.7%);
    **Competence 32.8%** (knowledge gap 24.0%, capability 8.8%);
    Environment 9.4%.
  - Median decisive error at step 7, visible symptoms at ~16;
    92% of successful runs respond to an error signal vs 37% of failed runs;
    26% of failed runs fabricate success;
    "repairs the wrong problem" = 39% of wasted execution;
    recoveries beyond ~5 steps rarely succeed.
  - Implications: validate assumptions early;
    verify diagnosis before repair;
    cap recovery;
    independently verify claimed success.
- **An Empirical Study on Failures in Automated Issue Solving** — Liu S. et al. arXiv:2509.13941, Sep 2025. — **[V-abs]**: 150 SWE-bench-Verified failures, 3 phases / 9 categories / 25 subcategories;
  agentic failures mostly "flawed reasoning and cognitive deadlocks";
  an Expert (supervisor) + Executor setup solved 22.2% of previously intractable issues.
  [S: 65% of failures from flawed reasoning, not lack of context.]
- **Understanding Code Agent Behaviour** — Majgaonkar, Fei, Li, Sarro, Ye. arXiv:2511.00197, Oct 2025. — **[V-abs]**: failed trajectories longer, higher variance;
  **fault localisation correct in 72-81% even of failed runs** — failure is in the fix, not finding the file.
- **Why Do Multi-Agent LLM Systems Fail?
  (MAST)** — Cemri et al. (Berkeley). arXiv:2503.13657. — **[V-abs]**: 14 failure modes in 3 categories: system design/specification, inter-agent misalignment, **task verification**;
  1600+ traces, kappa 0.88.
- **All Smoke, No Alarm:
  Oracle Signals in Agent-Authored Test Code** — Banik, Chowdhury, Shamim. arXiv:2606.18168, AITest 2026. — **[V-abs]**: 86,156 test patches / 33,596 agent PRs;
  **80.2% contain weak or no oracle (assertion) signals**;
  strong oracles raise merge odds (OR 1.28).
- **Where Do AI Coding Agents Fail?
  Failed Agentic PRs** — Ehsani et al. arXiv:2601.15195, MSR 2026. — **[V-abs]**: 33k agent PRs;
  docs/CI/build tasks merge most, **performance and bug-fix tasks least**;
  rejected PRs larger, touch more files, often fail CI;
  categories: unwanted features, agent misalignment with repo workflow, duplicates, lack of reviewer engagement.
- **Why Agentic-PRs Get Rejected** — Nakashima et al. arXiv:2602.04226. — **[S]**: 654 rejected PRs, 7 agent-only rejection modes;
  67.9% have no explicit reviewer feedback.
- **Understanding the Rejection of Fixes Generated by Agentic PRs** — arXiv:2606.13468. — **[S]**: 46.41% of agent bug fixes rejected.
- **Testing with Coding Agents** (Milanese et al.) arXiv:2610.35297 — **[S]**: 114,134 Java PRs;
  agents add tests more (OR 1.50-1.58) but modify existing tests less (OR 0.70-0.76).

---

## 5. Distilled evidence-backed principles for skill design

1. **Encode what the model cannot infer;
   omit what it already knows.** Gains concentrate where procedural knowledge is underrepresented in pretraining (SkillsBench domain table:
   SWE only +11.6 vs science +28.8);
   92/98 public SWE skills had no effect (SWE-Skills-Bench);
   repo overviews don't help (Gloaguen).
   Highest-value content: invariants, format constraints, data sources + quirks, project-specific conventions, tools to use (SkillsBench §Discussion;
   Gloaguen tool-mention result).
2. **Compact and focused beats comprehensive.** Compact/standard +19-21.5 pp vs comprehensive +0.7 pp;
   1-3 skills > 4+ (SkillsBench).
   Instruction count degrades adherence (IFScale);
   length alone hurts (Levy;
   Du).
   Shorter targeted tool descriptions match augmented ones (Hasan).
   Counterweight:
   ACE's brevity-bias finding — don't compress away domain specifics;
   cut generic content, keep specific gotchas.
3. **Put deterministic work into scripts with calibrated defaults.** Top SkillsBench pattern;
   program skills beat text skills (ASI +11.3% over AWM;
   SpeedRunner;
   CodeAct up to +20%;
   Voyager).
   But scripts raise security risk (2.12x vulnerability odds, Liu et al.) and an un-debuggable solver can hurt (SkillsBench negative tasks) — keep scripts small, readable, and failure-reporting.
4. **State applicability boundaries, a fast path, and fallbacks;
   never a single mandatory heavy pipeline.** SkillsBench negatives (heavy pipeline displacing better default);
   downstream-utility "execution burden";
   harmful skills override explicit task instructions (SWE-Skills-Bench).
   Skills should defer to the user's task and to the existing code (stale-file study: 90.1% followed stale guidance).
5. **Build in verification with an external signal.** Self-correction without feedback fails (Huang 2023);
   80.2% of agent tests lack real oracles;
   26% of failed runs fabricate success;
   process rubrics rarely met (SkillForgeBench);
   verification is a top multi-agent failure category (MAST);
   smell study: 69% lack validation step.
   Skills should name the concrete check (command, assertion, artifact property) that proves "done."
6. **Target epistemic failures: check premises, re-read the spec, verify the diagnosis.** 57.9% of decisive errors are epistemic (false premise 30.7%, spec neglect 14.9%);
   fault localisation is usually right but fixes are wrong (Majgaonkar);
   "repairs the wrong problem" wastes 39% of execution.
7. **Description is the routing contract: specific triggers, distinct vocabulary, no overlap with siblings.** Agents discover via frontmatter (SkillsBench: task-specific descriptions are a gain pattern;
   self-generated packs never discovered).
   Name+description alone is a weak signal at scale (SkillRouter, 29-44 pt drop) and lexical overlap between skills misroutes (Dela Rosa).
   Relevance != utility: route by required operations (Cheng et al.).
8. **Human-authored and iterated against real failures beats model-generated one-shot.** Self-generated skills -8 to -11.5 pp (SkillsBench);
   LLM-generated AGENTS.md -0.5 to -2% at +20% cost (Gloaguen);
   coverage-guided refinement +25-30 pp over initial skill (SkillPlumber).
   Evaluate each skill with a with/without comparison;
   usage is not utility (SkillFlow).
9. **Markdown is advice, not enforcement.** Hard rules (permissions, network, destructive actions) belong in gates/hooks (Dhuri;
   Schmotz approval carry-over).
   Adherence decays over a long session (McMillan OR 0.944/function) — put critical checks at the point of action rather than only at the top.
10. **Keep project-coupled facts out of global skills, or make them discovered at runtime.** Project-coupled skills drift most (Huang 2611.04456);
    version-mismatched guidance hurts (SWE-Skills-Bench v1);
    stale files override code (Xu & Wu).
    Avoid time-sensitive content.
11. **Treat skills as a supply chain.** 26.1% of marketplace skills have a vulnerability;
    ~20% of downstream adaptations add security-sensitive instructions;
    injection hides in long files and scripts.
    Personal skills authored in-repo with review are the low-risk case;
    vendored third-party skills need reading.
12. **Compose via explicit structure when multiple skills apply.** DAG/stage-plan orchestration beats flat invocation (AgentSkillOS;
    Cheng et al.);
    routing should check set compatibility (R3-Skill).

Weak / null evidence to note: file structure, position and size of a config file had no detectable effect on adherence of a trivial rule (McMillan) — the "keep it short" argument rests on aggregate-performance results (SkillsBench, IFScale), not on per-rule adherence.
Smell prevalence (Hong et al.) is not linked to outcomes.

---

## 6. Evidence on which TYPES of skills give the most value in engineering work

High value (evidence-backed):
- **Verification / "definition of done" skills** — external checks, real assertions, independent verification of claimed success.
  Supported by: 80.2% weak oracles;
  26% fabricated success;
  process rubrics < completion;
  MAST verification failures;
  Huang self-correction.
- **Debugging / diagnosis discipline** (hypothesis -> evidence -> verified diagnosis before repair;
  cap recovery loops).
  Supported by:
  Failure-as-a-Process (false premise 30.7%, wrong-problem repair 39% of waste);
  Liu 2025 (reasoning failures, Expert-Executor supervision +22.2%).
- **Specification-adherence / requirements-capture skills** — re-reading and tracking explicit requirements (spec neglect 14.9%;
  strict-requirement scoring collapses to 12.6-40.9%, SkillForgeBench).
- **Knowledge-gap skills for niche tools/APIs/formats** with scripts — knowledge gap 24% of decisive errors;
  SkillsBench largest gains in underrepresented domains;
  specialized SWE skills were the only helpful ones in SWE-Skills-Bench.
- **Repository-convention / tooling skills** that tell the agent which commands to run (test runner, package manager, slow suites) — instructions are followed (Gloaguen tool-use 1.6x vs ~0);
  efficiency gains (Lulla -28.6% runtime;
  Khatri fewer blind suite runs).
- **Repo-workflow alignment for PRs** (CI must pass, small focused diffs, no unwanted features) — Ehsani: rejected agent PRs are larger, fail CI, add unwanted features;
  bug-fix and performance PRs merge least.
- **Review / supervision patterns** — Expert-Executor oversight (Liu 2025);
  MAST taxonomy for multi-agent setups.
- **Learning-from-failure / skill-maintenance loops** — ReasoningBank, ACE, SkillPlumber: skills improved from failed trajectories outperform static ones.

Low or negative value (evidence-backed):
- Generic best-practice SWE skills restating what models know (92/98 null).
- Repository overviews / architecture summaries (Gloaguen).
- Auto-generated skills or context files without curation (SkillsBench, Gloaguen).
- Template-heavy skills that override task instructions (SWE-Skills-Bench).
- Exhaustive "comprehensive" documentation skills (+0.7 pp).
