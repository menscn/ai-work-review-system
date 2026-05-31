# Usage Scenarios

Use these scenarios to explain or validate the one-time builder skill.

## Scenario 1: First Run Bootstrap

User intent:

```text
帮我初始化一个本地工作复盘系统
```

Expected builder flow:

1. Confirm the target directory.
2. Check whether existing files or a previous workspace are present.
3. Ask or infer whether personalization and Git should happen now.
4. Create the runtime workspace with `scripts/bootstrap_workspace.py` or equivalent file operations.
5. Run `scripts/check_workspace.py`.
6. Explain the raw source, compiled wiki, schema/rules, and log layers.
7. Hand off to the generated `AGENTS.md`, root `index.md`, `log.md`, and `80_技能与规则/`.
8. Tell the user the builder skill can be deleted after handoff.

Success criteria:

- `00_收件箱/` exists and has no `index.md`.
- `log.md` exists.
- Every formal root folder has `index.md`.
- `80_技能与规则/` contains runtime workflows, checks, schemas, and memory files.
- `ingest-source.md`, `query-wiki.md`, and `lint-wiki.md` exist under runtime workflows.
- The final message states that ordinary daily work should use the runtime workspace rules.

## Scenario 2: Existing Workspace Repair

User intent:

```text
这个复盘系统好像缺了一些目录，帮我修一下
```

Expected builder flow:

1. Read the existing root structure and runtime `AGENTS.md` if present.
2. Compare structure with the workspace contract.
3. Produce a repair plan before writing.
4. Add missing scaffolding without overwriting user-edited runtime files.
5. Ensure `log.md` and the ingest/query/lint workflows exist.
6. Run a structural check.
7. Hand off again.

Success criteria:

- User-authored materials are preserved.
- Existing customized rules are not overwritten without confirmation.
- Remaining gaps are listed clearly.

## Scenario 3: Runtime Rule Upgrade

User intent:

```text
我想调整这套系统的日终复盘规则
```

Expected builder flow:

1. Load existing `AGENTS.md`, root `index.md`, `log.md`, and relevant files under `80_技能与规则/`.
2. Ask what behavior should change if the request is ambiguous.
3. Update the runtime workflow or memory files after confirmation.
4. Keep the change scoped to foundational rules, not ordinary daily records.
5. Append the rule upgrade to `log.md` if the workspace is already active.
6. Hand off with the new rule location and usage note.

Success criteria:

- The change is written to runtime files, not just this builder skill.
- The user knows which file now controls the behavior.

## Scenario 4: Daily Work After Handoff

User intent:

```text
我要下班了，帮我复盘今天
```

Expected behavior:

Do not use this builder skill as the operator. Load the workspace's runtime `AGENTS.md` and follow its daily close workflow.

Success criteria:

- The assistant uses runtime rules and user preferences.
- The builder skill is only reactivated if the user asks to repair, migrate, or change foundational rules.
