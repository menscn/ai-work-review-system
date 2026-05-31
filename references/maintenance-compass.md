# Maintenance Compass

Use this to prevent the workspace from decaying.

This is a runtime workflow. It relies on AI judgment, user preferences, and source context. Helper scripts can surface candidates, but they do not make maintenance decisions.

## Cadence

- Daily light maintenance: indexes, task status, source links, pending AI outputs.
- Weekly maintenance: stale tasks, orphan files, unarchived outputs, missing indexes.
- Monthly deep maintenance: archived projects, oversized domain pages, rule cleanup, health report.

## Checks

Look for:

- Missing indexes outside `00_收件箱/`.
- Files absent from nearest index.
- Index links to missing files.
- Long `waiting` or `blocked` tasks.
- AI outputs stuck in inbox.
- Project pages with no recent activity.
- Domain pages too large to maintain.
- Rules that duplicate or conflict.
- Conclusions with no source.
- Missing `log.md` entries for meaningful ingest, archive, repair, migration, or rule changes.
- Raw source files that appear to have been overwritten.

## Output

Produce a maintenance plan first. Classify actions:

- `safe-auto`
- `needs-choice`
- `needs-approval`
- `manual-only`

Use multiple-choice clarification when uncertain.

## Decision Principle

Prefer preserving useful context over mechanical tidiness. A file is not stale just because it is old, and a draft is not disposable just because its filename contains "草稿". Explain the reason and risk before proposing archive or cleanup.

Use `workflows/lint-wiki.md` for structured wiki health checks. If maintenance changes formal pages, indexes, archives, memory, or rules, append a maintenance entry to root `log.md`.
