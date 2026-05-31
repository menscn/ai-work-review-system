# AI Work Review System

[![License: PolyForm Noncommercial](https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue.svg)](LICENSE)
[![Skill](https://img.shields.io/badge/type-Agent%20Skill-111827.svg)](SKILL.md)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](scripts/validate_skill.py)
[![Changelog](https://img.shields.io/badge/changelog-available-059669.svg)](CHANGELOG.md)
[![Language](https://img.shields.io/badge/language-English%20%7C%20%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-black.svg)](README.zh-CN.md)

[English](README.md) | [简体中文](README.zh-CN.md)

AI Work Review System is a one-time agent skill that builds a self-running local Markdown LLM Wiki for office work. It creates the workspace, rules, workflows, indexes, templates, logs, and handoff instructions. After handoff, the generated workspace runs on its own through `AGENTS.md`, `index.md`, `log.md`, and `80_技能与规则/`.

This is not a daily chatbot prompt. It is a builder skill for creating an AI-operable work knowledge base.

## Install

Install with an agent-skills compatible installer:

```bash
npx skills add https://github.com/menscn/ai-work-review-system
```

Or copy this repository into your local skills directory and make sure the agent can discover `SKILL.md`.

## Use It

Ask your AI agent:

```text
Use $ai-work-review-system to build and hand off a local AI work review system.
```

The skill will guide the agent to create a runtime workspace. After the handoff, ordinary daily work should use the generated workspace rules, not this builder skill.

## What It Builds

The generated workspace follows a local LLM Wiki pattern:

- `00_收件箱/`: raw intake for source materials and pending AI outputs.
- `10_每日记录/` through `70_每日复盘/`: compiled work wiki pages.
- `80_技能与规则/`: runtime schemas, workflows, checks, templates, and memory.
- `AGENTS.md`: the runtime operating contract for future AI sessions.
- `index.md`: the navigation entrypoint for the workspace.
- `log.md`: append-only operation log for ingest, saved query results, lint, archive, repair, migration, and rule upgrades.

## Why It Matters

- Your original materials stay untouched as source of truth.
- AI-generated outputs must pass a review gate before entering formal folders.
- Future AI sessions can read the workspace rules and continue without this skill.
- Daily review, task extraction, decision capture, and knowledge maintenance become repeatable workflows instead of ad hoc chat history.
- Git can be used as an optional audit trail for approved changes.

## Scenario Tutorials

### Scenario 1: Create a personal work review system

Use this when you want a clean local framework for daily records, projects, tasks, AI outputs, and review notes.

Prompt:

```text
Use $ai-work-review-system to build and hand off a local AI work review system in ./my-workspace.
```

Expected value:

- A ready-to-use workspace with folders, indexes, runtime rules, and log file.
- A clear handoff note telling future AI sessions to follow `AGENTS.md`.
- A system you can keep using even if this builder skill is removed.

### Scenario 2: Turn messy materials into a durable wiki

Use this after the workspace exists and you have dropped meeting notes, documents, links, or AI drafts into `00_收件箱/`.

Prompt to your AI agent inside the generated workspace:

```text
Follow AGENTS.md and ingest the new inbox materials into the wiki.
```

Expected value:

- Raw materials remain unchanged.
- The AI creates or updates project, domain, task, or review pages.
- Important claims keep source paths.
- `index.md` and `log.md` are updated when durable changes are made.

### Scenario 3: End-of-day review

Use this at the end of a workday to turn activity into decisions, tasks, risks, and next actions.

Prompt to your AI agent inside the generated workspace:

```text
Follow AGENTS.md. I am done for today; review my workday and prepare tomorrow's focus.
```

Expected value:

- A concise daily review plan.
- Human tasks and AI-preparable tasks are separated.
- Pending AI outputs remain review-gated.
- The workspace stays navigable through indexes and log entries.

## License

This repository is source-available, not open source.

- Non-commercial personal learning, research, and internal experimentation are allowed.
- Commercial use is not allowed without separate written permission.
- See [LICENSE](LICENSE) for the current license terms.

Commercial use includes selling, bundling, consulting delivery, paid training, SaaS integration, or internal business deployment for revenue-generating work.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Commercial Licensing

If you want to use this project in a company, paid product, consulting delivery, training business, or other commercial setting, contact the author(menscn@163.com) for a separate license.

## Support

If this project saves you time, you can support continued maintenance here:

**WeChat Pay**

![WeChat Pay](assets/sponsor/wechat-pay.png)

**Alipay**

![Alipay](assets/sponsor/alipay.jpg)
