---
name: ai-work-review-system
description: One-time bootstrapper for an inbox-first local AI work review and LLM Wiki workspace. Use when the user wants to create, repair, migrate, upgrade, personalize, or hand off a self-running Markdown knowledge base framework with AGENTS.md, indexes, logs, workflows, schemas, Git audit support, and non-destructive source handling. Do not use for ordinary daily operation after handoff; the generated workspace rules own daily ingest, query, review, lint, and maintenance.
---

# AI Work Review System Builder

## Purpose

Build and hand off a local AI work review workspace that can run without this skill.

This is a one-time builder, not the long-term operator. It creates a self-running Markdown LLM Wiki framework for office work: raw intake, compiled work wiki, runtime rules, indexes, audit log, workflow references, templates, and optional Git support. After a successful handoff, the user may delete this builder skill; future sessions should follow the generated `AGENTS.md`, root `index.md`, `log.md`, and files under `80_技能与规则/`.

Use this skill again only when the user asks to initialize a new workspace, repair broken structure, migrate versions, upgrade foundational rules, or intentionally rerun personalization.

## Builder Modes

Classify the request before acting:

- **Bootstrap**: create a new runtime workspace. Read `references/bootstrap-system.md`, `references/personalization-onboarding.md`, `references/handoff-and-deactivation.md`, and `references/git-setup-and-audit.md` if Git is relevant.
- **Repair**: fix a partially created or drifted workspace. Read `references/bootstrap-system.md`, `references/maintenance-compass.md`, and `references/handoff-and-deactivation.md`.
- **Upgrade**: update runtime rules, templates, or workflow files in an existing workspace. Read the existing runtime `AGENTS.md`, root `index.md`, `log.md`, relevant files under `80_技能与规则/`, and `references/handoff-and-deactivation.md`.
- **Personalize**: create or revise the assistant profile and user preference files. Read `references/personalization-onboarding.md` and the current runtime memory files if present.
- **Explain or demo**: explain what the system creates or validate the builder on a small example. Read `references/usage-scenarios.md`.

If the user asks for ordinary daily work after a workspace exists, do not keep using this skill as the operator. Load the workspace's own `AGENTS.md` and follow its runtime rules.

## Hard Gates

Apply these gates while this builder skill is active:

1. Confirm the target workspace before creating or changing files.
2. Detect whether the target already contains a workspace by checking for `AGENTS.md`, root `index.md`, `log.md`, and numbered folders.
3. If the target contains user files or an existing workspace, produce a short plan before writing.
4. Treat bundled scripts as scaffolding helpers only. They may create directories, copy templates, check structural invariants, inspect Git config, or show metadata. They must not decide the value, meaning, or review status of work materials.
5. Use AI judgment for semantic work: personalization, workflow fit, source meaning, wiki compilation rules, review tone, and user preference adaptation.
6. Do not write long-term preferences, overwrite templates, initialize Git, delete files, batch move files, or commit Git without explicit confirmation.
7. Preserve user material. The builder may create scaffolding, but it must not rewrite, classify, or archive source materials as if it were the runtime operator.
8. End every successful bootstrap, repair, migration, or upgrade with a handoff note: where runtime rules live, how future sessions should operate, what remains pending, and that this builder skill can be deleted unless future system-level changes are needed.

## Workspace Contract

The created runtime workspace uses this LLM Wiki layout:

```text
<workspace>/
├── AGENTS.md
├── index.md
├── log.md
├── 00_收件箱/
├── 10_每日记录/index.md
├── 20_项目/index.md
├── 30_领域/index.md
├── 40_外部资料/index.md
├── 50_输出物/index.md
├── 60_待办/index.md
├── 70_每日复盘/index.md
├── 80_技能与规则/
│   ├── index.md
│   ├── core/
│   ├── workflows/
│   ├── maintenance/
│   ├── memory/
│   ├── schemas/
│   ├── checks/
│   ├── migrations/
│   └── system-version.md
└── 90_归档/index.md
```

Layer mapping:

- `00_收件箱/`: raw intake for source materials and pending AI outputs.
- `10_每日记录/` through `70_每日复盘/`: compiled work wiki pages.
- `80_技能与规则/`: runtime schema, workflows, templates, checks, and memory.
- `log.md`: append-only operational log for ingest, saved query results, lint, archive, repair, migration, and rule upgrades.

`00_收件箱/` stays structure-free at bootstrap. It has no `index.md`, no required subfolders, and no preloaded examples.

## Runtime Handoff

At the end of bootstrap or upgrade, tell the user:

- The workspace now owns daily operation through `AGENTS.md`, root `index.md`, `log.md`, and `80_技能与规则/`.
- Daily ingest, query, review, lint, maintenance, and AI collaboration should follow the runtime files under `80_技能与规则/`.
- This builder skill can be deleted after handoff. Use it again only for system-level creation, migration, repair, or deliberate rule upgrades.
- Scripts are optional helpers, not semantic reviewers.

## Bundled Resources

Use references only as needed:

- `references/bootstrap-system.md`: build or repair the runtime workspace.
- `references/personalization-onboarding.md`: collect user preferences and write runtime memory.
- `references/handoff-and-deactivation.md`: complete the transition from builder skill to runtime workspace.
- `references/git-setup-and-audit.md`: initialize Git only after confirmation.
- `references/usage-scenarios.md`: explain or validate expected behavior.

Scripts are optional scaffolding helpers:

- `scripts/bootstrap_workspace.py`: create the runtime skeleton and seed rule/template files.
- `scripts/check_dependencies.py`: inspect Git availability and config.
- `scripts/check_workspace.py`: validate structural invariants.
- `scripts/scan_inbox.py`: list inbox file metadata only.
- `scripts/next_task_id.py`: generate a suggested task ID.
- `scripts/classify_cleanup_candidates.py`: provide weak filename-based cleanup hints only.
- `scripts/git_snapshot.py`: inspect Git status or make a confirmed commit.
- `scripts/validate_skill.py`: smoke-test this skill package.

Never use scripts to bypass builder gates or replace AI/user judgment.
