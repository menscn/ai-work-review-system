# Ingest Source

Use this runtime workflow when the user asks to import, organize, summarize, or turn raw material into durable wiki pages.

## Goal

Compile source material into the workspace wiki without mutating the original source.

## Required Context

- `AGENTS.md`
- root `index.md`
- `log.md`
- nearest relevant folder `index.md`
- source file paths or user-provided material
- `80_技能与规则/core/inbox-policy.md`
- `80_技能与规则/core/layered-index-policy.md`

## Process

1. Identify whether the material is raw source, pending AI output, external reference, task evidence, meeting note, or unknown.
2. Preserve raw source. Do not rewrite files in `00_收件箱/` or archived source records.
3. Decide target page type: daily record, project page, domain page, external reference, output, task page, or review page.
4. Extract facts, decisions, tasks, risks, open questions, and reusable knowledge.
5. Mark unsupported claims as `待确认`.
6. Create or update compiled wiki pages with source links.
7. Update the nearest `index.md`; update parent indexes only when navigation changes materially.
8. Append an entry to root `log.md`.

## Output Rules

- Use Markdown links between related wiki pages.
- Keep indexes navigational; do not copy long content into indexes.
- Prefer one stable page per durable concept rather than many duplicate summaries.
- Ask before moving, deleting, archiving, or treating pending AI output as approved.
