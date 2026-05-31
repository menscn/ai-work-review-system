# Handoff And Deactivation

Use this at the end of every bootstrap, repair, migration, or upgrade.

## Handoff Goal

The builder skill must leave behind a runtime workspace that can operate without the builder skill.

After a successful handoff, the builder skill can be deleted. The generated workspace must contain enough rules, workflows, indexes, templates, and logs for future AI sessions to operate without the original skill.

After handoff, ordinary work is governed by:

- `AGENTS.md`
- root `index.md`
- root `log.md`
- `80_技能与规则/core/`
- `80_技能与规则/workflows/`
- `80_技能与规则/maintenance/`
- `80_技能与规则/memory/`

## Handoff Checklist

Before declaring the system ready, verify:

- `AGENTS.md` exists and clearly describes runtime rules.
- Root `index.md` explains the folder system.
- Root `log.md` exists and describes append-only operation logging.
- `00_收件箱/` exists and has no `index.md`.
- Formal root folders have `index.md`.
- Runtime references are copied under `80_技能与规则/`.
- `80_技能与规则/workflows/ingest-source.md`, `query-wiki.md`, and `lint-wiki.md` exist.
- `80_技能与规则/memory/assistant-profile.md` exists or the user intentionally deferred personalization.
- Any Git setup was confirmed by the user.
- Open assumptions and deferred decisions are listed.

## Deactivation Rule

After a successful handoff, do not keep using this skill for daily work.

For future daily work, the assistant should:

1. Read the runtime `AGENTS.md`.
2. Read the root `index.md`.
3. Read only the relevant runtime workflow or memory files.
4. Use AI judgment and user preferences for semantic decisions.

Use this builder skill again only for:

- Creating a new workspace.
- Repairing broken structure.
- Migrating to a new version.
- Updating foundational rules or templates.
- Re-running personalization intentionally.

## Handoff Message

End with a concise note covering:

- Workspace path.
- What was created or changed.
- Which runtime files now control daily behavior.
- What the user should say next for normal daily use.
- That the builder skill can be deleted after handoff.
- When to call this builder skill again if system-level repair, migration, or rule upgrades are needed.

Do not frame scripts as the daily operating layer. They are helper tools for structure, metadata, and Git support.
