# Changelog

All notable changes to Product Designer are listed here. Versions follow semantic versioning.

## v0.5.2

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `make_prototype.py` made up a team and a plan when `app.json` had none: a person called Robin, "Small plan", "9 a month" and
  "Everything works for 7 more days". The People screen now comes only with `people` or `roles`. The Plan screen comes only with `plan`. A
  grace period comes only from `plan.grace_days`. The sample keeps all five screens and 31 states.
- Fixed: the usage bar on the Plan screen showed an invented count. It now counts your own rows.
- Fixed: an impossible date such as 2026-99-99 and `roles` given as one word were accepted. Both now stop with a reason.

## v0.5.1

- The page has a new title: "Product Designer: from an idea to screens you can click". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/make_prototype.py` makes a clickable prototype from one small file: list, one thing, form, people and plan, with 31 states, on
  phone and desktop, light and dark. The words and fields are yours, the contrast is computed and the "long" states stretch your own fields.
- New: it lists the sentences that promise something ("Everything works for 7 more days"), so you decide if they are true.
- New: `--states` writes the list of states to go through on the real app. Tests included.
- Changed: one founder without a design system is the default. `SKILL.md` is shorter and starts with a prototype, not with a brief.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `product-designer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
