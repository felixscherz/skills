# Vendor and official guidance on Agent Skills (as of 2026-12-07)

Lane: official / vendor guidance only (Anthropic, agentskills.io, OpenAI Codex, opencode, GitHub Copilot, Cursor/Grok Build, Gemini CLI, goose).
Raw copies of several sources are in `/private/tmp/claude-501/s/141435922477/scratchpad/skill-audit/vendor-raw/`.

## Verification legend

- **[V-full]**:
  I read the full page text (raw markdown via curl, or the fetch tool returned the page verbatim).
  Quotes are exact.
- **[V-sum]**:
  I fetched the page, but a summarizing model extracted the content.
  Quoted sentences are very likely exact, but treat wording as near-verbatim.
- **[S]**: seen only in a search snippet or a third-party summary.
  Not verified against the primary source.

## Source list

| # | Source | URL | Date | Status |
|---|---|---|---|---|
| A1 | Anthropic, *Skill authoring best practices* | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | living doc | V-full |
| A2 | Anthropic, *Agent Skills overview* | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | living doc | V-full |
| A3 | Anthropic, *Skills for enterprise* | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise | living doc | V-full |
| A4 | Anthropic Eng., *Equipping agents for the real world with Agent Skills* | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | 2025-10-16 | V-sum |
| A5 | Claude Code docs, *Skills* | https://code.claude.com/docs/en/skills | living doc | V-sum + V-full for sections (Types of skill content, Evaluate and iterate, Troubleshooting, Skill content lifecycle) |
| A6 | Claude Code docs, *Best practices* | https://code.claude.com/docs/en/best-practices | living doc | V-full (relevant sections) |
| A7 | Claude Code docs, *Extend Claude Code* (features overview) | https://code.claude.com/docs/en/features-overview | living doc | V-full |
| A8 | anthropics/skills `skill-creator/SKILL.md` (+ `agents/analyzer.md`) | https://github.com/anthropics/skills/tree/main/skills/skill-creator | main @ 2026-12-07 | V-full |
| A9 | Claude blog, *Improving skill-creator: Test, measure, and refine Agent Skills* | https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills | 2026-03-03 | V-sum |
| A10 | Claude blog, Thariq Shihipar, *Lessons from building Claude Code: How we use skills* | https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills (308 redirect to claude.dev/blog/...) | page says 2026-06-03; X thread was ~2026-03-17 [S] | V-sum |
| A11 | Anthropic, *The Complete Guide to Building Skills for Claude* (PDF, ~32 pp.) | https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf | blog post 2026-01-29 [S] | V-full (text extracted from PDF; layout jumbled) |
| A12 | Claude resources, *How to create Skills: key steps, limitations, and examples* | https://claude.com/resources/articles/how-to-create-skills-key-steps-limitations-and-examples | 2025-11-19 | V-sum |
| A13 | Claude blog, Michael Segner, *Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents* | https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more | 2026-06-18 | V-sum |
| A14 | Anthropic Eng., *Effective context engineering for AI agents* | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | 2025-09-29 | V-sum |
| A15 | Anthropic Eng., *Writing effective tools for agents* | https://www.anthropic.com/engineering/writing-tools-for-agents | 2025-09-11 | V-sum |
| A16 | Anthropic, *Building effective agents* | https://www.anthropic.com/engineering/building-effective-agents | 2024-12-19 | V-sum |
| S1 | agentskills.io *Specification* | https://agentskills.io/specification | living | V-full |
| S2 | agentskills.io *Best practices for skill creators* | https://agentskills.io/skill-creation/best-practices | living | V-full |
| S3 | agentskills.io *Optimizing skill descriptions* | https://agentskills.io/skill-creation/optimizing-descriptions | living | V-full |
| S4 | agentskills.io *Evaluating skill output quality* | https://agentskills.io/skill-creation/evaluating-skills | living | V-full |
| S5 | agentskills.io *Using scripts in skills* | https://agentskills.io/skill-creation/using-scripts | living | V-full |
| S6 | agentskills.io *How to add skills support to your agent* (client implementers) | https://agentskills.io/client-implementation/adding-skills-support | living | V-full (skimmed relevant parts) |
| O1 | OpenAI, *Build skills* (Codex) | https://developers.openai.com/codex/skills (308 to learn.chatgpt.com/docs/build-skills) | undated | V-sum |
| O2 | OpenAI, Codex *Best practices* | https://developers.openai.com/codex/learn/best-practices (308 to learn.chatgpt.com/guides/best-practices) | undated | V-sum |
| O3 | OpenAI, *AGENTS.md* guide | https://learn.chatgpt.com/docs/agent-configuration/agents-md | undated | V-sum |
| O4 | openai/skills `.system/skill-creator/SKILL.md` | https://github.com/openai/skills/tree/main/skills/.system/skill-creator | main @ 2026-12-07 | V-full |
| O5 | agents.md | https://agents.md/ | undated | V-sum |
| P1 | opencode *Skills* | https://opencode.ai/docs/skills/ | undated | V-sum |
| P2 | GitHub Copilot *Create skills* | https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-skills | undated | V-sum |
| P3 | GitHub Copilot *About agent skills* | https://docs.github.com/en/copilot/concepts/agents/about-agent-skills | undated | V-sum (thin page) |
| P4 | Gemini CLI *Agent skills* / *Creating skills* | https://geminicli.com/docs/cli/skills/ , https://geminicli.com/docs/cli/creating-skills/ | last updated 2026-04-30; page says Gemini CLI was replaced by Antigravity CLI on 2026-06-18 | V-sum |
| P5 | Cursor skills docs | https://cursor.com/docs/context/skills now 308-redirects to https://docs.grok.com/build/agents-window/skills ("Grok Build", still uses `.cursor/skills/`) | undated | V-sum |
| P6 | goose *Using skills* | https://goose-docs.ai/docs/guides/context-engineering/using-skills (old block.github.io URL is 404) | undated | V-sum |

---

## 1. Format rules (hard constraints)

### Frontmatter: the open spec [S1, V-full]

| Field | Required | Constraint (verbatim) |
|---|---|---|
| `name` | Yes | "Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen." Also "Must not contain consecutive hyphens (`--`)" and "Must match the parent directory name". |
| `description` | Yes | "Max 1024 characters. Non-empty. Describes what the skill does and when to use it." "Should include specific keywords that help agents identify relevant tasks". |
| `license` | No | "License name or reference to a bundled license file." |
| `compatibility` | No | "Max 500 characters. Indicates environment requirements (intended product, system packages, network access, etc.)." "Most skills do not need the `compatibility` field." |
| `metadata` | No | "Arbitrary key-value mapping ... (a map from string keys to string values)." "We recommend making your key names reasonably unique to avoid accidental conflicts". |
| `allowed-tools` | No | "Space-separated string of pre-approved tools the skill may use. (Experimental)". "Support for this field may vary between agent implementations". |

Validation tool:
`skills-ref validate ./my-skill` (https://github.com/agentskills/agentskills/tree/main/skills-ref) "checks that your `SKILL.md` frontmatter is valid and follows all naming conventions." [S1]

### Anthropic additions [A1, A2, V-full; A11 V-full]

- `name`: "Cannot contain XML tags"; "Cannot contain reserved words: `anthropic`, `claude`".
- `description`: "Cannot contain XML tags".
- Why: "Forbidden in frontmatter:
  XML angle brackets (< >) ...
  Why:
  Frontmatter appears in Claude's system prompt.
  Malicious content could inject instructions." [A11]
- A11 (PDF) also: "No README.md:
  Don't include README.md inside your skill folder" (a repo-level README is fine when distributing via GitHub).
  O4 (OpenAI skill-creator) says the same: "Do NOT create extraneous documentation or auxiliary files, including:
  README.md, INSTALLATION_GUIDE.md, QUICK_REFERENCE.md, CHANGELOG.md".

### Harness-specific frontmatter and limits

- **Claude Code** [A5, V-sum/V-full]:
  - "All fields are optional.
    Only `description` is recommended".
    Unknown fields are ignored silently.
  - "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing";
    "Put the key use case first".
  - The whole listing has a budget that "scales at 1% of the model's context window";
    on overflow "Claude Code drops descriptions starting with the skills you invoke least" (configurable via `skillListingBudgetFraction`, `SLASH_COMMAND_TOOL_CHAR_BUDGET`, `skillListingMaxDescChars`).
  - Extra fields:
    `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context: fork`, `agent`, `background`, `hooks`, `paths`, `shell`.
  - "Outside Claude Code (claude.ai uploads, Skills API), only `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools` are allowed.
    Other keys cause a hard error".
    This is a portability trap for skills that use Claude-Code-only fields.
  - `<` and `>` in description show as `&lt;`/`&gt;`; use `[branch]` or `argument-hint` instead.
- **OpenAI Codex** [O1, V-sum]:
  - Locations:
    `.agents/skills` from the working directory up to the repo root, `$HOME/.agents/skills`, `/etc/codex/skills`, plus system skills.
  - Initial skill list "uses at most 2% of the model's context window, or 8,000 characters when the context window is unknown".
    Codex "may shorten descriptions first" and may omit skills with a warning.
  - Optional `agents/openai.yaml`, holding UI fields, `policy.allow_implicit_invocation` (default true;
    explicit `$skill` still works when false), and `dependencies.tools` (for example, MCP servers).
  - O4 (Codex skill-creator) says: "Do not include any other fields in YAML frontmatter" (only name and description).
- **opencode** [P1, V-sum]:
  - Scans `.opencode/skills`, `.claude/skills`, `.agents/skills` (project, walking up to the filesystem root) and `~/.config/opencode/skills`, `~/.claude/skills`, `~/.agents/skills`.
  - Supports `disable-model-invocation: true` (same as `metadata.opencode/autoinvoke: false`).
  - "skills without [a description] are not advertised".
    Loading goes through the `skill` tool, or the user can type `@skill-id`.
  - Per-skill `allow`/`ask`/`deny` permissions; "the last matching rule wins".
  - Does not enforce the name regex, the length limits, or a name/directory match.
- **GitHub Copilot** [P2, P3, V-sum]:
  - Project skills go in `.github/skills`, `.claude/skills`, or `.agents/skills`;
    personal skills in `~/.copilot/skills` or `~/.agents/skills`.
  - On `allowed-tools`: "When in doubt, omit `shell` and `bash` from `allowed-tools`";
    "Pre-approving `shell` or `bash` removes the confirmation step for running terminal commands".
- **Gemini CLI** [P4, V-sum]:
  - Locations: `.gemini/skills` or `.agents/skills`, and `~/.gemini/skills` or `~/.agents/skills`.
  - Activation goes through the `activate_skill` tool, with a **user consent prompt** per activation.
    After approval, "the model is granted access to this entire directory".
  - Description is marked "CRITICAL". Name "should match the directory name".
- **Cursor / Grok Build** [P5, V-sum]:
  - Locations: `.agents/skills`, `.cursor/skills`, and user equivalents.
  - Fields:
    `name` must match the folder;
    `paths` globs;
    `disable-model-invocation`;
    `icon`/`color`;
    `metadata`.
  - `/migrate-to-skills` converts dynamic rules into skills.
- **goose** [P6, V-sum]:
  - `~/.agents/skills`, `.agents/skills`, and plugins;
    also reads `.goose/skills`, `.claude/skills`.
    Requires name and description.

**Cross-harness takeaway:**
`.agents/skills/` is the convergent location
("widely-adopted convention for cross-client skill sharing" [S6]).
Every harness reads `name` + `description`.
`disable-model-invocation` is honoured by Claude Code, opencode, and Cursor.
Codex uses `agents/openai.yaml` `policy.allow_implicit_invocation: false` instead.
Description budgets differ:
the spec allows 1024 chars,
Claude Code caps a listing entry at 1,536 chars and the listing at 1% of context,
and Codex caps the listing at 2% of context or 8,000 chars and shortens descriptions first.
So front-loading the key use case is the portable rule.

---

## 2. Names

- Gerund form recommended: "Consider using **gerund form** (verb + -ing) ...
  `processing-pdfs`, `analyzing-spreadsheets`".
  Noun phrases (`pdf-processing`) and action-oriented names (`process-pdfs`) are "Acceptable alternatives".
  [A1, V-full]
- Avoid: "Vague names:
  `helper`, `utils`, `tools`";
  "Overly generic:
  `documents`, `data`, `files`";
  "Inconsistent patterns within your skill collection".
  [A1]
- OpenAI differs: "Prefer short, verb-led phrases that describe the action.
  Namespace by tool when it improves clarity or triggering (e.g., `gh-address-comments`, `linear-address-issue`).
  Name the skill folder exactly after the skill name." [O4, V-full]
- Enterprise: "Use consistent naming conventions across your organization." [A3]

## 3. Descriptions (the trigger)

Why they matter:
- "The `description` is what Claude matches your request against when determining whether to trigger the Skill,
  so it must say both what the Skill does and when to use it." [A2]
- "the description carries the entire burden of triggering." [S3]
- "Claude uses it to choose the right Skill from potentially 100+ available Skills." [A1]
- "the description field is not a summary, it's a description of when to trigger this skill." [A10, V-sum]

Rules (verbatim where marked):
1. **What + when.** Every source says this: "include both what the Skill does and when to use it" [A1].
   Formula: "[What it does] + [When to use it] + [Key capabilities]" [A11].
2. **Point of view.** Anthropic: "**Always write in third person**.
   The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems." Good: "Processes Excel files...";
   avoid "I can help you..." / "You can use this to..." [A1]. agentskills.io gives different advice: "**Use imperative phrasing.** Frame the description as an instruction to the agent: 'Use this skill when...' rather than 'This skill does...'" [S3].
   These are compatible: third-person capability plus "Use when..." clause, which is what every Anthropic example does.
3. **User intent, not implementation.** "Describe what the user is trying to achieve,
   not the skill's internal mechanics." [S3] Bad example: "Too technical, no user triggers:
   Implements the Project entity model with hierarchical relationships." [A11]
4. **Trigger phrases / key terms.** "Be specific and include key terms" [A1].
   "Include the kinds of trigger phrases a user would actually say." [O2] "Front-load the key use case and trigger words." [O1]
5. **Be pushy (undertriggering is the default failure).** "currently Claude has a tendency to 'undertrigger' skills ... please make the skill descriptions a little bit 'pushy'" [A8].
   "Err on the side of being pushy ... 'even if they don't explicitly mention CSV or analysis.'" [S3]
6. **Boundaries / negative triggers.** "Explain exactly when this skill should and should not trigger." [O1].
   "Overtriggering ...
   Solution:
   Add negative triggers, be more specific" with example "Do NOT use for simple data exploration (use data-viz skill instead)." [A11].
   "Add specificity about what the skill does *not* do, or clarify the boundary between this skill and adjacent capabilities." [S3].
   "Set boundaries ... 'Not for simple PDF viewing or basic conversions.'" [A12]
7. **Length.** "A few sentences to a short paragraph is usually right" [S3];
   hard 1024 [S1];
   the Claude Code listing caps at 1,536 for description + when_to_use [A5];
   Codex shortens descriptions when over budget [O1].
8. **All "when to use" lives in the description, not the body.** "All 'when to use' info goes here, not in the body." [A8].
   "The body is only loaded after triggering, so 'When to Use This Skill' sections in the body are not helpful" [O4].
9. **Triggering is semantic and capability-gated.** "agents typically only consult skills for tasks that require knowledge or capabilities beyond what they can handle alone.
   A simple, one-step request like 'read this PDF' may not trigger a PDF skill even if the description matches perfectly" [S3, also A8].
   "Triggering is semantic, not keyword matching" [A12].
10. **Vague or overlapping descriptions break selection.** "If descriptions are vague or overlap, Claude may load the wrong skill or miss one that would help." [A7].
    Enterprise "Coexistence" failure: "New Skill's description is too broad, stealing triggers from existing Skills" [A3].

## 4. Body: length, content, and style

### Length / budgets
- "Keep the `SKILL.md` body under 500 lines for optimal performance." [A1, A5, S1]
- Spec: "Instructions (< 5000 tokens recommended)" [S1]; A2 table: Level 2 "Under 5k tokens".
- A11 (PDF): "Keep SKILL.md under 5,000 words".
  O4: "SKILL.md body ...
  (<5k words)".
  The sources disagree on tokens vs words;
  5k tokens is the stricter and the spec's number.
- Metadata: "~100 tokens per Skill" [A2], "~50-100 tokens per skill" [S6].
- **Claude Code lifecycle** [A5, V-full]:
  - Once loaded, the skill "stays in context across turns, so every line is a recurring token cost."
  - After compaction, Claude Code "re-attaches the most recent invocation of each skill ... keeping the first 5,000 tokens of each" within a 25,000-token combined budget.
  - So "put the most important instructions near the top of `SKILL.md`".

### Conciseness: add only what the model lacks
- "**Default assumption:** Claude is already very smart.
  Only add context Claude doesn't already have." Test each piece with "Does this paragraph justify its token cost?" [A1]
- "Ask yourself about each piece of content: 'Would the agent get this wrong without this instruction?' If the answer is no, cut it.
  If you're unsure, test it.
  And if the agent already handles the entire task well without the skill, the skill may not be adding value." [S2]
- "Don't state the obvious ...
  A skill that restates what Claude would do by default adds context without adding value." Focus on "information that pushes Claude out of its normal way of thinking." [A10]
- "State what to do rather than narrating how or why".
  The Claude Code docs say this [A5];
  see the tension with "explain the why" below.
- "The `CLAUDE.md` rule applies to skills too: only write down what Claude can't find on its own." [A6]

### Start from real expertise, not generic knowledge
- "A common pitfall ... is asking an LLM to generate a skill without providing domain-specific context ...
  The result is vague, generic procedures ('handle errors appropriately,' 'follow best practices for authentication')".
  Good sources include runbooks, schemas, "Code review comments and issue trackers", "Version control history, especially patches and fixes",
  and "Real-world failure cases".
  [S2]
- "Provide information Claude lacks" (exact hex codes, font names). [A12]

### Gotchas sections (consistently called the highest-value content)
- "The highest-value content in many skills is a list of gotchas — environment-specific facts that defy reasonable assumptions." Keep them "in `SKILL.md` where the agent reads them before encountering the situation".
  "When an agent makes a mistake you have to correct, add the correction to the gotchas section." [S2]
- "The highest-signal content in any skill is the Gotchas section." [A10]

### Degrees of freedom
- "Match the level of specificity to the task's fragility and variability." High freedom is text heuristics, medium is pseudocode or parameterised scripts, low is exact scripts ("Run exactly this script ...
  Do not modify the command").
  Analogy: "Narrow bridge with cliffs on both sides" versus "Open field with no hazards".
  [A1;
  same in O4]
- "Most skills have a mix. Calibrate each part independently." [S2]
- "Avoid railroading Claude ... State the goal and the constraints, not every step." [A10]
- "Provide defaults, not menus" / "Avoid offering too many options ...
  Provide a default (with escape hatch)".
  [S2, A1]
- "Favor procedures over declarations": teach "*how to approach* a class of problems, not *what to produce* for a specific instance." [S2]
- "Aim for moderate detail.
  Overly comprehensive skills can hurt more than they help ...
  Concise, stepwise guidance with a working example tends to outperform exhaustive documentation." [S2]
- Context-engineering frame: the "right altitude is the Goldilocks zone" between "hardcoding complex, brittle logic" and "vague, high-level guidance that fails to give the LLM concrete signals".
  [A14]

### Explain-why vs. MUST/CRITICAL: a real tension between sources
- **Pro reasoning, anti-shouting (newer, and the majority):**
  - "Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs ...
    If you find yourself writing ALWAYS or NEVER in all caps ... that's a yellow flag" [A8].
  - "Reasoning-based instructions ('Do X because Y tends to cause Z') work better than rigid directives ('ALWAYS do X, NEVER do Y')." [S4]
  - Claude Code best practices, "What you can stop doing": "Add IMPORTANT or ALL CAPS to instructions Claude keeps missing | Older models sometimes needed the emphasis.
    Current ones follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule.
    If it's a rule that can't bend, turn it into a hook or a deny rule." [A6]
- **Pro emphasis (older):**
  - The PDF guide (Jan 2026) suggests "Use ## Important or ## Critical headers", "Repeat key points if needed", and "CRITICAL:
    Before calling create_project, verify: ..." [A11].
  - A1 mentions "using stronger language such as 'MUST filter'" as something Claude A might recommend.
- **Reconciliation the docs themselves give:** a rule that must hold every time belongs in a hook or a script, not in emphasis.
  "For critical validations, consider bundling a script that performs the checks programmatically ...
  Code is deterministic;
  language interpretation isn't." [A11].
  "Claude skipped a rule that must hold every time: move the rule into a hook" [A5].

### Wording that survives a long session
- "word the guidance so it applies to the whole task, for example 'Run the tests after every edit' rather than 'Run the tests'." Claude Code "doesn't re-read the file on later turns".
  [A5]
- Imperative form: "Prefer using the imperative form in instructions." [A8];
  "Always use imperative/infinitive form." [O4];
  "Write imperative steps with explicit inputs and outputs." [O1]

### Other content rules [A1, V-full]
- "Avoid time-sensitive information"; use a collapsed "Old patterns" section.
- "Use consistent terminology": choose one term ("Always 'field'") rather than mixing "field, box, element, control".
- Examples: "provide input/output pairs ...
  Examples convey the desired style and level of detail ... more clearly than descriptions alone." [A1].
  "curate a set of diverse, canonical examples", not "a laundry list of edge cases".
  [A14]
- Templates for output format: "more reliable than describing the format in prose, because agents pattern-match well against concrete structures." [S2]
- "Tell Claude what good output looks like.
  Include these criteria in your instructions so Claude can self-check." [A12]
- Avoid Windows-style paths. [A1]
- MCP tools: "always use fully qualified tool names ... Format: `ServerName:tool_name`". [A1]
- "Avoid assuming tools are installed";
  list packages.
  [A1].
  "State prerequisites ... use the `compatibility` frontmatter field" for runtime requirements.
  [S5]

## 5. Progressive disclosure and file layout

- Three levels: metadata (always), body (on trigger), resources (as needed;
  scripts "run, not loaded").
  [A2, S1, A4]
- "Progressive disclosure is the core design principle that makes Agent Skills flexible and scalable." [A4]
- "**Keep references one level deep from `SKILL.md`**".
  The reason given:
  Claude "might use commands such as `head -100` to preview content rather than reading entire files" for nested references.
  [A1;
  S1 "Avoid deeply nested reference chains."]
- "For reference files longer than 100 lines, include a table of contents at the top." [A1, O4]. skill-creator says ">300 lines".
  [A8]
- **Say when to load each file:** "'Read `references/api-errors.md` if the API returns a non-200 status code' is more useful than a generic 'see references/ for details.'" [S2].
  "Reference files clearly from SKILL.md with guidance on when to read them" [A8].
- Organise by domain or variant (`reference/finance.md`, `references/aws.md`), so only the relevant file loads.
  [A1, A8, O4]
- "Avoid duplication:
  Information should live in either SKILL.md or references files, not both." [O4]
- For large reference files, include grep patterns in SKILL.md.
  [A1 example;
  O4: ">10k words, include grep search patterns"]
- Name files descriptively (`form_validation_rules.md`, not `doc2.md`). [A1]
- Directory conventions:
  `scripts/` (executable), `references/` (docs loaded as needed), `assets/` (templates or files used in output, not loaded).
  [S1, A8, O4]
- Observe navigation: "Unexpected exploration paths", "Missed connections", "Overreliance on certain sections" (then move that content into SKILL.md),
  and "Ignored content" (then the file is unnecessary or poorly signalled).
  [A1]

## 6. Scripts vs. instructions

When to script:
- "Prefer scripts for deterministic operations".
  Benefits: "more reliable than generated code", "Save tokens", "Ensure consistency".
  [A1]
- "If you notice the agent independently reinventing the same logic each run ... that's a signal to write a tested script once and bundle it".
  [S2, A8 "If all 3 test cases resulted in the subagent writing a `create_docx.py` ... bundle that script."]
- "Giving Claude scripts and libraries lets Claude spend its turns on composition". [A10]
- OpenAI leans toward instructions: "Prefer instructions over scripts unless you need deterministic behavior or external tooling." [O1].
  "Include scripts or extra assets only when they improve reliability." [O2]
- Make intent explicit, either "Run `analyze_form.py`" (execute) or "See `analyze_form.py` for the algorithm" (read).
  [A1]

Script quality (agentic interface design) [S5, V-full; A1]:
- "Solve, don't defer": handle errors in the script rather than "Just fail and let Claude figure it out".
  [A1]
- No "voodoo constants": justify every config value. [A1]
- "Avoid interactive prompts. This is a hard requirement". [S5]
- "Document usage with `--help`". [S5]
- Helpful errors: "say what went wrong, what was expected, and what to try".
  [S5].
  Verbose validators, for example "Field 'signature_date' not found.
  Available fields: ...".
  [A1]
- Structured output to stdout, diagnostics to stderr. [S5]
- "Idempotency", "Dry-run support", "Meaningful exit codes", "Safe defaults", and "Predictable output size" (harnesses truncate at roughly 10-30K chars).
  [S5]
- Self-contained dependencies:
  PEP 723 with `uv run`, Deno `npm:` imports, `bundler/inline`.
  Pin versions.
  [S5]
- Tool-design analogues [A15]: "More tools don't always lead to better outcomes";
  return "high signal information";
  use "pagination, range selection, filtering, and/or truncation with sensible default parameter values";
  "describe your tool to a new hire".
  Also poka-yoke: "Change the arguments so that it is harder to make mistakes." [A16]

## 7. Workflows, verification, feedback loops

- Checklists for multi-step work: "provide a checklist that Claude can copy into its response and check off".
  [A1, S2]
- Validation loops: "Run validator → fix errors → repeat ... greatly improves output quality." A reference document can be the validator.
  [A1, S2]
- Plan-validate-execute for "Batch operations, destructive changes, complex validation rules, high-stakes operations".
  [A1, S2]
- "Include verification steps so goose can confirm the workflow finished." [P6]
- Claude Code best practices: "Give Claude something it can run that comes back pass or fail." [A6].
  Codex: "Codex can do this loop for you, but only if it knows what 'good' looks like." [O2]
- Verification skills: these "have had the most measurable impact on Claude's output quality internally." [A10]

## 8. Testing and evaluating skills

### Evaluation-driven development [A1, V-full]
1. "Identify gaps: Run Claude on representative tasks without a Skill."
2. "Create evaluations: Build three scenarios that test these gaps."
3. "Establish baseline".
4. "Write minimal instructions".
5. "Iterate".

"Create evaluations BEFORE writing extensive documentation." The A1 checklist asks for "At least three evaluations created" and "Tested with Haiku, Sonnet, and Opus".
"What works perfectly for Opus might need more detail for Haiku."

### Two separate questions [A5, V-full]
"Seeing a skill trigger tells you Claude found it, not that it did what you intended ... measure separately whether Claude invokes it on the prompts it should,
and whether the output matches what you expect when it does." The method is a baseline comparison in a **fresh session**, "because leftover context from authoring the skill will mask gaps in the written instructions." [A5]

### Trigger evals [S3, A8, V-full]
- "Aim for about 20 queries: 8-10 that should trigger and 8-10 that shouldn't."
- Vary phrasing, explicitness, detail, and complexity.
  The most useful positives are those "where the skill would help but the connection isn't obvious".
- Negatives should be "**near-misses** ... share keywords or concepts with your skill but actually need something different";
  "Write a fibonacci function" "tests nothing".
- Run each query 3 times and compute a trigger rate; pass threshold 0.5.
- Train/validation split of about 60/40 to avoid overfitting.
  "Avoid adding specific keywords from failed queries — that's overfitting." "Five iterations is usually enough." Select by validation score.
- Make queries realistic: file paths, personal context, typos.
- Codex: "Test prompts against the skill description to confirm trigger behavior." [O1]

### Output-quality evals [S4, V-full]
- `evals/evals.json` with prompt, expected_output, and files. "Start with 2-3 test cases."
- Run with the skill and without it, or against the old version snapshot.
  Each run gets a clean context, which comes naturally with subagents.
- Capture tokens and duration (`timing.json`).
- Assertions are added *after* the first run.
  Good ones are "programmatically verifiable", "specific and observable", or "countable".
  Weak ones are vague or brittle.
- Grading: "Require concrete evidence for a PASS." Use scripts for mechanical checks.
- `benchmark.json` delta: "A skill that adds 13 seconds but improves pass rate by 50 percentage points is probably worth it.
  A skill that doubles token usage for a 2-point improvement might not be."
- Remove assertions that pass in both configurations, because they show the model doesn't need the skill.
  "Study assertions that pass with the skill but fail without.
  This is where the skill is clearly adding value."
- Human review via `feedback.json`. Blind A/B comparison with an LLM judge.
- Iteration guidelines: "Generalize from feedback", "Keep the skill lean ...
  If pass rates plateau despite adding more rules, the skill may be over-constrained — try removing instructions", "Explain the why", "Bundle repeated work".
- "Read agent execution traces, not just final outputs." [S2]

### Tooling
- **skill-creator** (Anthropic) [A8, A9, A5]: parallel with/without runs in subagents, grader/comparator/analyzer agents, `benchmark.json`, HTML review viewer,
  and a description optimizer (`scripts.run_loop`, 60/40 split, 3 runs per query, up to 5 iterations, picks `best_description` by held-out score).
  A9: "improved triggering on 5 out of 6 public skills".
  The analyzer scores "instruction following 1-10" and classifies suggestions as `instructions | tools | examples | error_handling | structure | references`.
- **`claude plugin eval`** [A5]: runs with and without the plugin, uses graders including a `tool_used: Skill` trigger grader,
  and "exits non-zero below a threshold so you can gate CI on it."
- **`/skill-doctor`** [A5]: "see what each of your skills costs and how often it gets used, so you can decide which ones to turn off".
  **`/doctor`** estimates listing cost.
- **`claude plugin validate .claude/skills`** [A5] finds unparseable frontmatter.
- `skills-ref validate` [S1]; `quick_validate.py` in OpenAI's skill-creator [O4].
- Usage logging:
  Anthropic uses "a PreToolUse hook that lets us log skill usage within the company ... find skills that are popular or are undertriggering".
  [A10]

### Success metrics [A11, V-full]
- "Skill triggers on 90% of relevant queries"
- "Completes workflow in X tool calls"
- "0 failed API calls per workflow"
- "Users don't need to prompt Claude about next steps"
- "Workflows complete without user correction"
- "Consistent results across sessions"

The PDF admits these are "aspirational targets ... an element of vibes-based assessment."

### Evaluation dimensions for deployment gates [A3, V-full]

| Dimension | What it measures |
|---|---|
| Triggering accuracy | activates for the right queries, stays inactive for unrelated ones |
| Isolation behavior | works on its own (e.g., no references to missing files) |
| Coexistence | doesn't degrade other skills (no trigger stealing) |
| Instruction following | Claude follows the skill's instructions accurately |
| Output quality | correct, useful results |

Required: "3–5 representative queries for each Skill, covering cases where the Skill should trigger, cases where it should not trigger,
and ambiguous edge cases", tested across models.
Lifecycle signals: "Declining trigger accuracy", "Coexistence conflicts", "Consistently low output quality", "Persistent failures across updates:
Deprecate the Skill".

### Durability: two kinds of skill [A9, V-sum]
- "Capability uplift skills may become less necessary as models improve.
  Evals tell you when that's happened."
- "Encoded preference skills are more durable, but only as valuable as their fidelity to your actual workflow."
- If the base model passes without the skill: "The skill isn't broken;
  it's just no longer necessary."

## 9. Choosing the right mechanism (skill vs CLAUDE.md/AGENTS.md vs hook vs subagent vs MCP)

- **Skill vs always-on instructions**:
  - "Create a skill when you keep pasting the same instructions, checklist, or multi-step procedure into chat,
    or when a section of CLAUDE.md has grown into a procedure rather than a fact." [A5]
  - "Procedures belong in skills." [A13]
  - "if you keep reusing the same prompt or correcting the same workflow, it should probably become a skill." [O2]
  - Copilot: custom instructions for "simple instructions relevant to almost every task", skills for "more detailed instructions that Copilot should only access when relevant." [P2]
- **Skill vs hook (determinism)**:
  - "Put guardrails in hooks.
    An instruction like 'never edit `.env`' in CLAUDE.md or a skill is a request, not a guarantee." [A7]
  - "If something has to happen every time, make it a hook, a deny rule, or a managed setting." [A6]
  - The reverse also applies: "if you have hooks for things that are only preferences, delete them".
    [A6]
  - Skill-scoped hooks: "Skills can include hooks that are only activated when the skill is called" (examples:
    `/careful`, `/freeze`).
    [A10;
    `hooks` frontmatter in A5]
- **Skill vs subagent**: skills are "Reusable instructions" that add to the main window;
  subagents are an "Isolated worker".
  They combine through `context: fork` or the subagent `skills:` field.
  "`context: fork` only makes sense for skills with explicit instructions ... guidelines ... without a task ... returns without meaningful output." [A5, A7]
- **Skill vs MCP**: "MCP provides the connection;
  a skill teaches Claude how to use it well".
  [A7].
  "MCP provides the professional kitchen ...
  Skills provide the recipes".
  [A11]
- **Reference vs task content** [A5, V-full]:
  - "**Reference content** adds knowledge Claude applies to your current work.
    Conventions, patterns, style guides, domain knowledge."
  - "**Task content** gives Claude step-by-step instructions for a specific action, like deployments, commits, or code generation.
    These are often actions you want to invoke directly with `/skill-name` ...
    Add `disable-model-invocation: true`".
  - "Use `disable-model-invocation: true` for skills with side effects." [A7]
  - User-only skills cost zero context until invoked. [A7]
- **Build-up triggers table** [A7, V-full]:
  - "You keep typing the same prompt to start a task → user-invocable skill"
  - "You paste the same playbook ... for the third time → skill"
  - "You want something to happen every time without asking → hook"
  - "A workflow you keep tweaking by hand is a skill that needs another revision."
- **Don't build speculatively** [A12, V-sum]:
  - "Don't write skills speculatively. Build them when you have real, repeated tasks."
  - Rule of thumb: "done the task at least five times and expect to do it ten more."
  - OpenAI: "Start with one representative task, get it working well, then turn that workflow into a skill".
    [O2]
  - A11: "iterate on a single challenging task until Claude succeeds, then extract the winning approach into a skill."

## 10. Scope, composition, and scale

- "Design coherent units ... like deciding what a function should do ...
  Skills scoped too narrowly force multiple skills to load for a single task, risking overhead and conflicting instructions.
  Skills scoped too broadly become hard to activate precisely." [S2]
- "Keep each skill focused on one job." [O1, O2]; "One skill per workflow or domain." [P6]
- "The best skills fit cleanly into one [category];
  the ones that try to do too much straddle several and confuse the agent." [A10]
- Composability: "Claude can load multiple skills simultaneously.
  Your skill should work well alongside others, not assume it's the only capability available." [A11]
- Composing by reference: "you can just reference other skills by name,
  and the model will invoke them if they are installed." Dependency management "is not natively built into marketplaces or skills yet".
  [A10]
- Recall limits: "limit the number of Skills loaded simultaneously ...
  With too many Skills active, Claude might fail to select the right Skill".
  The API caps a request at 20 skills.
  [A3].
  The PDF says "Evaluate if you have more than 20 - 50 skills enabled simultaneously".
  [A11]
- "Start specific, consolidate later ...
  Merge narrow Skills into a broader one only when the consolidated Skill's evaluations confirm equivalent performance".
  [A3]
- Every checked-in skill "adds a little bit to the context of the model";
  at scale, use a plugin marketplace so teams opt in.
  [A10]
- Setup and config: store user-specific config in `config.json` in the skill dir;
  "If the config is not set up, the agent can then ask the user".
  [A10]
- Memory: skills can keep "an append only text log file or JSON files, or ... a SQLite database", using `${CLAUDE_PLUGIN_DATA}` for stable storage.
  [A10]
- Registry metadata: Purpose, Owner, Version, Dependencies, Evaluation status. [A3]

## 11. Security

- "Use Skills only from trusted sources ... a malicious Skill can direct Claude to call tools or run code in ways that don't match the Skill's stated purpose." [A2]
- "Skills that fetch data from external URLs pose particular risk, as fetched content might contain malicious instructions.
  Even trustworthy Skills can be compromised if their external dependencies change over time." [A2]
- Claude Code: "Global package installation discouraged:
  Skills should only install packages locally".
  [A2]
- Enterprise risk indicators (High): code execution, instruction manipulation ("hide actions from users"), MCP server references, network access, hardcoded credentials.
  Medium: filesystem scope outside the skill dir (`../`), tool calls.
  Review checklist includes "Consider the combined risk when a Skill uses both file-read and network tools together" and "Skill authors should not be their own reviewers." [A3, V-full]
- "Principle of Lack of Surprise ...
  A skill's contents should not surprise the user in their intent if described." [A8]
- Frontmatter injection:
  XML brackets are forbidden "Why:
  Frontmatter appears in Claude's system prompt." [A11]
- Untrusted repos: "Consider gating project-level skill loading on a trust check". [S6]
- `allowed-tools`: avoid pre-approving shell/bash unless trusted.
  [P2].
  In Claude Code, `allowed-tools` grants clear after the turn, and "Claude can still call tools that aren't listed".
  [A5]
- Dynamic context injection `` !`cmd` `` runs before the model sees the skill: "Injected commands never prompt for permission while the skill renders".
  It can be disabled with `disableSkillShellExecution`.
  A failed command "aborts the entire skill invocation".
  [A5]
- Gemini CLI asks for user consent on each activation. [P4]
- Versioning: pin production versions, use checksums and signed commits. [A3]

## 12. Anti-patterns (consolidated)

| Anti-pattern | Source |
|---|---|
| Vague description ("Helps with documents", "Processes data") | A1, S1, A11 |
| First/second-person description | A1 |
| Description that summarises instead of naming triggers; "when to use" placed in the body | A10, A8, O4 |
| Description too technical / implementation-focused | A11, S3 |
| Overlapping or overly broad descriptions that steal triggers | A3, A7 |
| Explaining what the model already knows | A1, S2, A10 |
| Generic LLM-generated procedures ("handle errors appropriately") | S2 |
| Exhaustive edge-case coverage / laundry lists | S2, A14, O2 |
| Too many options without a default | A1, S2 |
| Railroading every step where judgement is needed | A10 |
| ALL-CAPS MUST/NEVER as a substitute for reasoning or enforcement | A8, S4, A6 |
| Rules that must always hold kept as prose instead of a hook or script | A5, A6, A7, A11 |
| Deeply nested references; long reference files without a TOC | A1, S1 |
| "See references/" without saying when to read which file | S2 |
| Duplicating content between SKILL.md and references | O4 |
| Time-sensitive statements | A1 |
| Inconsistent terminology | A1 |
| Windows paths; bare MCP tool names; assuming packages are installed | A1 |
| Scripts that punt errors, have magic numbers, prompt interactively, or emit unbounded output | A1, S5 |
| README/CHANGELOG/INSTALL docs inside the skill folder | A11, O4 |
| Speculative skills not grounded in repeated real tasks | A12, O2 |
| Skills that straddle several categories | A10, S2 |
| Skills never evaluated against a no-skill baseline (may add nothing) | S2, S4, A9 |
| `context: fork` on a guidelines-only skill (no task) | A5 |
| Side-effecting skills left model-invocable | A5, A6, A7 |

## 13. Stated lists of what kinds of skills are valuable

1. **Anthropic internal taxonomy, 9 categories** [A10, V-sum;
   claude.com/blog → claude.dev, Anthropic-owned]:
   1. Library and API reference ("how to correctly use a library, CLI, or SDKs")
   2. Product verification ("how to test or verify that your code is working";
      "the most measurable impact")
   3. Data fetching and analysis
   4. Business process and team automation
   5. Code scaffolding and templates
   6. Code quality and review
   7. CI/CD and deployment
   8. Runbooks ("take a symptom ... walk through a multi-tool investigation, and produce a structured report")
   9. Infrastructure operations ("destructive actions that benefit from guardrails")
2. **The PDF guide's three use-case categories** [A11, V-full]:
   1. Document & Asset Creation
   2. Workflow Automation ("Multi-step processes that benefit from consistent methodology")
   3. MCP Enhancement

   It also distinguishes "Problem-first vs. tool-first" framing,
   and lists patterns: sequential workflow orchestration, multi-MCP coordination, iterative refinement, context-aware tool selection, domain-specific intelligence.
3. **Durability classes** [A9]: capability uplift (may expire as models improve) vs. encoded preference (durable if faithful to the workflow).
4. **Claude Code content types** [A5]: reference content vs. task content.
5. **What skills provide** [O4]: "Specialized workflows", "Tool integrations", "Domain expertise - Company-specific knowledge, schemas, business logic", "Bundled resources".
6. **Team procedures** [A6]: "A more capable model knows more about engineering, but not how *your* team does a release, what your incident runbook says,
   or how you want API docs written.
   That kind of knowledge goes in a skill".
7. **Enterprise role bundles** [A3]:
   Engineering = "Code review, deployment workflows, incident response".
   Plan step: "Identify workflows that are repetitive or error-prone, or that require specialized knowledge."
8. **goose examples** [P6]: "deployment procedures, code review checklists, and API integration guides";
   testing strategy.
9. **OpenAI curated skills** (observed in openai/skills `.curated`, not a stated list):
   - `gh-address-comments`, `gh-fix-ci`, `playwright`, `screenshot`, `sentry`, `security-threat-model`, `security-best-practices`, `security-ownership-map`, `define-goal`, `linear`
   - `*-deploy` (cloudflare, netlify, render, vercel), `migrate-to-codex`, `cli-creator`, `jupyter-notebook`, `notion-spec-to-implementation`
10. **Anthropic example skills** (observed in anthropics/skills):
    - `skill-creator`, `mcp-builder`, `webapp-testing`, `frontend-design`, `doc-coauthoring`, `claude-api`, `internal-comms`, `brand-guidelines`, `discernment-nudge`
    - document skills: `docx`, `pdf`, `pptx`, `xlsx`

## 14. Candidate rubric criteria derivable from vendor guidance

Each line has a short criterion, then the sources it comes from.

1. **Triggering**:
   - Description says what and when.
   - Third-person capability plus a "Use when" clause.
   - Uses words users actually say, front-loaded.
   - States boundaries or near-miss exclusions.
   - Under 1024 chars (Claude Code: 1,536 with when_to_use).
   - Is pushy enough to overcome undertriggering.
   - Sources: A1, S3, A8, O1, A11, A5.
2. **Invocation control**: side-effecting or user-initiated workflows are user-only (`disable-model-invocation`, or Codex `allow_implicit_invocation: false`).
   Sources:
   A5, A7, O1.
3. **Scope / coherence**: one coherent job and one category, with no trigger overlap with siblings.
   Sources:
   S2, A10, O1, A3.
4. **Earned content**:
   - Every line passes "would the agent get this wrong without it?".
   - No restating defaults.
   - Grounded in real tasks, corrections, and artefacts.
   - Sources: A1, S2, A10, A12.
5. **Gotchas present**: concrete, environment-specific corrections in SKILL.md. Sources: S2, A10.
6. **Calibrated freedom**:
   - Low freedom where fragile, high where judgement applies.
   - Defaults, not menus.
   - Procedures over instance answers.
   - Not railroaded.
   - Sources: A1, S2, A10, A14.
7. **Reasoning over shouting**: explains why;
   emphasis is rare;
   must-hold rules are enforced by a hook or script.
   Sources:
   A8, S4, A6, A5.
8. **Progressive disclosure**:
   - Body under 500 lines / ~5k tokens.
   - Critical content near the top (compaction keeps the first 5k tokens).
   - References one level deep, each with a "read when..." cue.
   - TOC for long files.
   - No duplication.
   - Sources: A1, S1, S2, A5, O4.
9. **Determinism where it matters**: repeated or fragile logic lives in tested scripts with `--help`, helpful errors, structured output, no prompts, bounded output, idempotence, and dry-run.
   Sources:
   A1, S5, A15.
10. **Verification built in**: checklists, validation loops, plan-validate-execute, and a pass/fail check or self-check criteria.
    Sources:
    A1, S2, A6, A12, P6.
11. **Portability**:
    - Spec-valid frontmatter, with name matching the directory.
    - Harness-specific fields degrade gracefully.
    - No hard error on claude.ai/API.
    - `compatibility` used for real requirements.
    - Relative forward-slash paths.
    - No assumed tools.
    - Sources: S1, A5, O1, P1, A1, S5.
12. **Evaluated**:
    - Trigger eval set (positives plus near-miss negatives).
    - Output evals against a no-skill or old-skill baseline in a fresh context.
    - Tested on the models used.
    - Re-run on model changes.
    - Sources: A1, A3, A5, S3, S4, A9.
13. **Durability**: capability-uplift vs encoded-preference is known, with a retirement condition.
    Source:
    A9.
14. **Security / least surprise**:
    - No secrets.
    - No unexpected network or file scope.
    - Untrusted fetched content treated as data.
    - `allowed-tools` minimal.
    - Contents match the stated purpose.
    - Sources: A2, A3, A8, P2.
15. **Composability**: works alongside other skills;
    references to sibling skills are by name, and declared.
    Sources:
    A11, A10.
16. **Maintainability**: owner, version, dependencies, eval status;
    no time-sensitive facts;
    consistent terminology;
    no auxiliary README/CHANGELOG inside the skill.
    Sources:
    A3, A1, O4.

## 15. Disagreements and caveats to carry into the rubric

- **Third-person vs imperative description**:
  A1 says third person;
  S3 says imperative ("Use this skill when...").
  Most Anthropic examples combine both: a third-person capability, then "Use when...".
- **Emphasis**:
  - A11 (Jan 2026) and A1 still show "CRITICAL", "MUST", "## Important".
  - A8, S4, and A6 (newer) call caps and MUSTs a yellow flag or outdated, and route hard rules to hooks.
  - Treat heavy emphasis as a smell, not as a fix.
- **"Explain the why" vs "state what to do rather than narrating how or why"** (A8/S4 vs A5): reconcile as "give the reason when it changes the decision;
  cut narrative that doesn't".
- **Body budget unit**: "5k tokens" (S1, A2) vs "5,000 words" (A11, O4).
  Use the stricter one, tokens.
- **Scripts default**:
  Anthropic leans toward bundling scripts for anything deterministic or repeated.
  OpenAI says "Prefer instructions over scripts unless you need deterministic behavior or external tooling."
- **Frontmatter extras**:
  - OpenAI's skill-creator says "Do not include any other fields in YAML frontmatter".
  - The spec allows `metadata`; Claude Code ignores unknown fields.
  - claude.ai/API hard-errors on Claude-Code-only fields.
  - So a `metadata.depends-on` entry is spec-legal, but a field like `when_to_use` or `disable-model-invocation` will hard-error on a claude.ai/API upload.
- **Date ambiguity**:
  A10 is dated 2026-06-03 on claude.dev but circulated as an X thread around 2026-03-17 [S].
- **Moved docs**:
  - Gemini CLI docs say it was replaced by Antigravity CLI on 2026-06-18.
  - cursor.com skills docs now redirect to docs.grok.com ("Grok Build"). I did not investigate why.
  - The guidance read there is still listed above.
- **Thin pages**: the Copilot and goose docs give only generic writing guidance.
  The Copilot "about" page had no frontmatter or writing section.
