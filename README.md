# agent-stack

My AI stack — what I actually use. This is not a "top 50 tools" list: everything here is something I've tried myself, and each category is ranked from "I use this daily" to "worth knowing about".

🧪 tested, not in daily use · ⏳ not tested yet · unmarked = in daily use

> Generated from [`stack.yaml`](stack.yaml) by `scripts/sync.py`. Edit that file, not this one.

## Skills

### 1. [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)

Meta-skill that creates, tests and tunes other skills.

Walks an agent through the whole skill lifecycle: interviews the intent, drafts the skill, writes test prompts, runs evals, shows the results and iterates. Ships scripts for quantitative benchmarks and description tuning.

`212 423★ · last push 2026-12-22 · license none`

<details><summary>Install</summary>

**claude-code**

```sh
npx skills add anthropics/skills --skill skill-creator -a claude-code -g
```

**codex**

```sh
Built in — type `$skill-creator` in Codex, nothing to install.
```

**opencode**

```sh
npx skills add anthropics/skills --skill skill-creator -a opencode -g
```

**pi**

```sh
npx skills add anthropics/skills --skill skill-creator -a pi -g
```

**hermes**

```sh
cp -r skills/skill-creator ~/.hermes/skills/meta/skill-creator
```

</details>

## MCP / API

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
