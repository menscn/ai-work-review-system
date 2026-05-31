# Todo Engine

Use this for human tasks, AI tasks, and completion evidence.

## IDs

- Human task: `T-YYYYMMDD-序号`
- AI task: `AI-YYYYMMDD-序号`

Status values:

```text
done / open / waiting / blocked / cancelled
```

## Files

Organize by year and month under `60_待办/`:

```text
60_待办/YYYY/YYYY-MM/tasks.md
60_待办/YYYY/YYYY-MM/ai-tasks.md
60_待办/YYYY/YYYY-MM/done.md
```

Create indexes for year and month folders.

## Evidence

`done.md` must include completion evidence:

- Task ID.
- Completion date.
- Source or output path.
- Notes or remaining risk.

## AI Task Risk Classes

```text
safe-auto
needs-choice
needs-approval
manual-only
```

Ask before executing anything beyond `safe-auto`.
