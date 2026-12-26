# agent-stack

My AI stack — what I actually use. This is not a "top 50 tools" list: everything here is something I've tried myself, and each category is ranked from "I use this daily" to "worth knowing about".

🧪 tested, not in daily use · ⏳ not tested yet · unmarked = in daily use

> Generated from [`stack.yaml`](stack.yaml) by `scripts/sync.py`. Edit that file, not this one.

<details><summary>Contents</summary>

- [Skills](#cat-skills)
  - 1. [writing-skills](#entry-writing-skills)
  - 2. [ponytail](#entry-ponytail)
  - 3. [office-files (docx · pdf · pptx · xlsx)](#entry-office-files)
  - 4. [deep-research](#entry-deep-research)
  - 5. [dispatching-parallel-agents](#entry-dispatching-parallel-agents)
- [MCP / API](#cat-mcp-api)
  - 1. [Cloudflare MCP](#entry-cloudflare-mcp)

</details>

<a id="cat-skills"></a>

## Skills

<a id="entry-writing-skills"></a>

### 1. [writing-skills](https://github.com/obra/superpowers/tree/main/skills/writing-skills)

Writing skills as TDD — baseline failure first, then the smallest skill that fixes it.

From superpowers. Treats a skill like production code: run a pressure scenario, watch the agent fail without the skill, write the minimal skill, verify compliance, then close the loopholes the agent rationalises its way into. Plain Markdown, no scripts, works in any harness.

`343 985★ · last push 2026-12-25 · license MIT`

<details><summary>Install</summary>

**claude-code**

```sh
npx skills add obra/superpowers --skill writing-skills -a claude-code -g
```

**codex**

```sh
npx skills add obra/superpowers --skill writing-skills -a codex -g
```

**opencode**

```sh
npx skills add obra/superpowers --skill writing-skills -a opencode -g
```

**pi**

```sh
npx skills add obra/superpowers --skill writing-skills -a pi -g
```

**hermes**

```sh
cp -r superpowers/skills/writing-skills ~/.hermes/skills/meta/writing-skills
```

</details>

<a id="entry-ponytail"></a>

### 2. [ponytail](https://github.com/DietrichGebert/ponytail)

Makes coding agents think like a lazy senior dev — the best code is the code you never wrote.

A ruleset plus skills (review, audit, debt, gain) that push the agent to reuse instead of write and delete instead of add. Ships as a plugin for ~20 harnesses, with hooks and strength levels via /ponytail lite|full|ultra.

*Tested in Claude Code — it sold me.*

`219 968★ · last push 2026-12-26 · license MIT`

<details><summary>Install</summary>

**claude-code**

```sh
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

**codex**

```sh
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

**opencode**

```sh
opencode plugin add @dietrichgebert/ponytail
```

**pi**

```sh
pi install git:github.com/DietrichGebert/ponytail
```

**hermes**

```sh
npx skills add DietrichGebert/ponytail --skill ponytail -a hermes-agent -g
```

</details>

<a id="entry-office-files"></a>

### 3. [office-files (docx · pdf · pptx · xlsx)](https://github.com/anthropics/skills/tree/main/skills)

Anthropic's four document skills — read, write and edit Word, PDF, PowerPoint and Excel files.

One skill per format: docx, pdf, pptx and xlsx. They handle the ugly parts (OOXML internals, PDF forms and extraction, slide layouts, spreadsheets with formulas) so the agent does not hand-roll a converter. Useful for real documents no matter what the agent codes in.

*Tested — it just works.*

`212 427★ · last push 2026-12-22 · license none`

<details><summary>Install</summary>

**claude-code**

```sh
npx skills add anthropics/skills --skill docx --skill pdf --skill pptx --skill xlsx -a claude-code -g
```

**codex**

```sh
npx skills add anthropics/skills --skill docx --skill pdf --skill pptx --skill xlsx -a codex -g
```

**opencode**

```sh
npx skills add anthropics/skills --skill docx --skill pdf --skill pptx --skill xlsx -a opencode -g
```

**pi**

```sh
npx skills add anthropics/skills --skill docx --skill pdf --skill pptx --skill xlsx -a pi -g
```

**hermes**

```sh
cp -r anthropics/skills/skills/{docx,pdf,pptx,xlsx} ~/.hermes/skills/documents/
```

</details>

<a id="entry-deep-research"></a>

### 4. [deep-research](https://github.com/google-gemini/demolab/tree/main/skills/deep-research) ⏳

Multi-agent research — parallel subagents, primary sources, one cited report.

From Google's Gemini demos. Acts as a lead researcher: splits the topic into 3-5 non-overlapping sub-questions, spawns parallel research subagents with a search budget, cancels stalled tracks, then synthesizes a report with inline clickable citations and an Unresolved section for gaps.

`10 609★ · last push 2026-12-24 · license Apache-2.0`

<details><summary>Install</summary>

**claude-code**

```sh
npx skills add google-gemini/demolab --skill deep-research -a claude-code -g
```

**codex**

```sh
npx skills add google-gemini/demolab --skill deep-research -a codex -g
```

**opencode**

```sh
npx skills add google-gemini/demolab --skill deep-research -a opencode -g
```

**pi**

```sh
npx skills add google-gemini/demolab --skill deep-research -a pi -g
```

**hermes**

```sh
cp -r demolab/skills/deep-research ~/.hermes/skills/research/deep-research
```

</details>

<a id="entry-dispatching-parallel-agents"></a>

### 5. [dispatching-parallel-agents](https://github.com/obra/superpowers/tree/main/skills/dispatching-parallel-agents) ⏳

When 2+ tasks are independent, fan them out to one subagent per domain and review.

From superpowers. Tells the agent when parallel dispatch pays off (independent failures, separate subsystems) and when it does not (shared state, related bugs), how to scope each subagent's context, dispatch them all at once and integrate the results.

`343 985★ · last push 2026-12-25 · license MIT`

<details><summary>Install</summary>

**claude-code**

```sh
npx skills add obra/superpowers --skill dispatching-parallel-agents -a claude-code -g
```

**codex**

```sh
npx skills add obra/superpowers --skill dispatching-parallel-agents -a codex -g
```

**opencode**

```sh
npx skills add obra/superpowers --skill dispatching-parallel-agents -a opencode -g
```

**pi**

```sh
npx skills add obra/superpowers --skill dispatching-parallel-agents -a pi -g
```

**hermes**

```sh
cp -r superpowers/skills/dispatching-parallel-agents ~/.hermes/skills/meta/dispatching-parallel-agents
```

</details>

<a id="cat-mcp-api"></a>

## MCP / API

<a id="entry-cloudflare-mcp"></a>

### 1. [Cloudflare MCP](https://github.com/cloudflare/mcp-server-cloudflare) ⏳

Cloudflare's MCP servers — account, docs, Workers and more, from the agent.

A set of MCP servers for Cloudflare services (docs, browser rendering, containers, observability and more). The recommended general-purpose entry point is the API server at https://mcp.cloudflare.com/mcp (repo: cloudflare/mcp).

`4 557★ · last push 2026-12-21 · license Apache-2.0`

<details><summary>Install</summary>

**claude-code**

```sh
claude mcp add --transport http cloudflare https://mcp.cloudflare.com/mcp
```

**codex**

```sh
codex mcp add cloudflare --url https://mcp.cloudflare.com/mcp
```

**opencode**

```json
// opencode.json
{ "mcp": { "cloudflare": { "type": "remote", "url": "https://mcp.cloudflare.com/mcp" } } }
```

**hermes**

```sh
hermes mcp add cloudflare --url https://mcp.cloudflare.com/mcp
```

</details>

---

Last GitHub check: 2026-12-26
