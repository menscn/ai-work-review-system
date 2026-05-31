# Bootstrap System

Use this when creating or repairing a runtime workspace.

## Builder Boundary

Bootstrap creates the self-running system that will run later. It does not operate the user's daily work after handoff, and the builder skill can be deleted after a successful handoff.

Use scripts for deterministic scaffolding only:

- create folders;
- render or copy templates;
- inspect Git configuration;
- run structural checks.

Use AI judgment for user-specific design:

- which workflow emphasis fits the user's work;
- how strict the review gate should feel;
- what tone the assistant should use;
- which examples or defaults would reduce friction;
- what should remain deferred.

## Preflight

1. Confirm the target directory.
2. Check whether the directory already contains `AGENTS.md`, root `index.md`, `log.md`, or numbered folders.
3. If user files or a previous workspace exists, produce a short plan before writing.
4. Ask whether Git should be configured now or deferred.
5. Run personalization onboarding unless the user wants to defer it.

## Create Workspace

Create this runtime LLM Wiki structure:

```text
AGENTS.md
index.md
log.md
00_收件箱/
10_每日记录/index.md
20_项目/index.md
30_领域/index.md
40_外部资料/index.md
50_输出物/index.md
60_待办/index.md
70_每日复盘/index.md
80_技能与规则/index.md
80_技能与规则/core/
80_技能与规则/workflows/
80_技能与规则/maintenance/
80_技能与规则/memory/
80_技能与规则/schemas/
80_技能与规则/checks/
80_技能与规则/migrations/
80_技能与规则/system-version.md
90_归档/index.md
```

Layer mapping:

- `00_收件箱/`: raw intake for source materials and pending AI outputs.
- `10_每日记录/` through `70_每日复盘/`: compiled work wiki.
- `80_技能与规则/`: schema, workflows, checks, templates, and memory.
- `log.md`: append-only operation log.

`00_收件箱/` must remain empty. Do not create an `index.md` or required subfolder inside it.

## Seed Runtime Rules

Copy or render templates from `schemas/`:

- `AGENTS.md.template` to `AGENTS.md`
- `root-index.md.template` to `index.md`
- `log.md.template` to `log.md`
- `folder-index.md.template` to each formal folder index
- `assistant-profile.md.template` to `80_技能与规则/memory/assistant-profile.md`

Copy runtime references into `80_技能与规则/` so future AI sessions can operate without this builder skill.

## Git

Initialize Git only after user confirmation. See `git-setup-and-audit.md`.

Recommended first commit:

```text
init: create AI work review system
```

## Handoff

After creating or repairing the workspace:

1. Run a structural check.
2. Explain the raw source, compiled wiki, schema/rules, and log layers in plain language.
3. State that future daily operation should follow the generated `AGENTS.md`, root `index.md`, `log.md`, and `80_技能与规则/`.
4. State that this builder skill can be deleted after handoff.
5. List deferred personalization, Git, or migration tasks.
6. Point to `handoff-and-deactivation.md` for the final handoff language.
