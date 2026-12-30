<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Product Designer Agent: Every state of every screen as comparable options. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Product Designer Agent: AI agent skill for Claude, ChatGPT and Gemini

<h3>The product designer that draws the expired, empty and error screens too.</h3>

Works in Claude Code, ChatGPT, Gemini, Codex, Cursor and GitHub Copilot.

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.3.0" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/product-designer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a one-line brief for an invite flow, then the error and expired states that brief left out." width="100%"></picture></p>

</div>

**Product Designer Agent** is a free, open-source AI agent skill. It draws every state of every screen as comparable options and hands engineering a precise picture. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Pick by looking</h3>

<img align="right" src="assets/row-1.svg" alt="Pick by looking: quoted from the worked example" width="470">

You get the options side by side with what each costs to build and what you lose without it.

<br clear="all">

<h3>Each role sees its own screen</h3>

<img align="right" src="assets/row-2.svg" alt="Each role sees its own screen: quoted from the worked example" width="470">

The same state is worked out for everyone who can open it, so viewers are not an afterthought.

<br clear="all">

<h3>Five people before you build</h3>

<img align="right" src="assets/row-3.svg" alt="Five people before you build: quoted from the worked example" width="470">

It writes the test plan and turns what people did into changes.

<br clear="all">

<h3>Checked at phone size</h3>

<img align="right" src="assets/row-4.svg" alt="Checked at phone size: quoted from the worked example" width="470">

Tap targets, text size and contrast are measured, not judged by eye.

<br clear="all">

**What it won't do:** the visual system or brand look (use the [Design Lead Agent](https://github.com/bhaweshtibrewal/design-lead-agent)) or building the components (use the [UI Engineer Agent](https://github.com/bhaweshtibrewal/ui-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Product Designer agent turns a spec into screens people can use, and draws instead of describing.

1. **User flows.** A flow table and a Mermaid chart: entry points, happy path, every error branch and every exit.
2. **State inventory.** One table per screen, before any drawing.
3. **Rendered options.** Two to four comparable options with a build cost line each, sent to the design lead's
   decision page.
4. **Safe captures.** A local harness and a documented Playwright command at 1440 and 390 px in each theme.
5. **Phone and accessibility pass.** Touch targets, field sizes, computed contrast and status beyond colour.
6. **Five-user usability test.** Tasks, script, notes table and how to read five results.
7. **Hand-off.** A picture plus notes engineers can build from.
8. **House-look defaults.** The shared never-list, switchable item by item in the design doc.
9. **Original layouts and safe samples.** References set the bar but not the layout, and sample data uses a checked
   invented company with computed numbers.
10. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/product-designer-agent.md`, detects what it
    can and asks at most 5 questions with defaults (never a secret, never over your edits).

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/product-designer-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add product-designer -- npx -y bhaweshtibrewal-crew --only product-designer-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/product-designer-agent.md` (this role's answers). If they are missing it detects what it can from your project,
asks at most 5 short questions with a default for each and shows what it will save before saving it. Say "skip" to use
the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a secret (only
the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/product-designer-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes. Never draw a feature the product cannot deliver.
- Draw, don't describe. A decision is made by looking at options side by side.
- Use the design system's tokens and components. Never invent colours or one-off styles.
- Use placeholder names in drawings: Company A, Company B, User 1. Never real-sounding invented names.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Design the settings screen, every state."
- "Draw three options for this empty screen."
- "Make a gallery of every app screen in light and dark."
- "What states does this screen need before we build it?"
- "Prepare the hand-off for engineering for the picked option."
- "Check these screens on a phone."
- "This screen looks different for admins and viewers. Draw both."

## Example prompts

```text
Map the invite-a-teammate flow from the spec in docs/invite.md: every entry point, every error branch and where it ends. Then write the state inventory.

Draw three options for the empty project screen at 1440 and 390 px in light and dark. Capture them with the Playwright loop.

Plan a five-user usability test for the new checkout flow and give me the notes table to fill in.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Product Designer Agent is one folder in the open Agent Skills format (`skills/product-designer-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install product-designer-agent@bhaweshtibrewal` or copy `skills/product-designer-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/product-designer-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/product-designer-agent
mkdir -p ~/.agents/skills && cp -R product-designer-agent/skills/product-designer-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Product Designer Agent?

Product Designer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It draws every state of every screen as comparable options and hands engineering a precise picture.

### Is Product Designer Agent a Claude skill?

Yes. Product Designer Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Product Designer Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Product Designer Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/product-designer-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Product Designer Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Product Designer Agent installed?

Run `npx skills add bhaweshtibrewal/product-designer-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Product Designer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install product-designer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/product-designer-agent
/plugin install product-designer-agent@product-designer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/product-designer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/product-designer-agent
cp -R product-designer-agent/skills/product-designer-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/product-designer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/product-designer-agent/SKILL.md          the workflow (Agent Skills format)
skills/product-designer-agent/references/       playbooks, templates and checklists the workflow loads
skills/product-designer-agent/references/house-look-defaults.md   reference
skills/product-designer-agent/references/sample-data-and-references.md   reference
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic turns off checks that only apply to video-study repos
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/product-designer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Product Designer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
