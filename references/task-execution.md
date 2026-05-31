# Task Execution

Use this runtime workflow for daytime collaboration and ordinary office tasks after the workspace has been handed off.

## Preflight Audit

Before executing, answer internally:

1. What is the user's real goal?
2. Is the available material sufficient?
3. Are there ambiguities, missing facts, or risks?
4. Does this require a local skill or plugin?
5. Will it modify source files, formal indexes, tasks, memory, or Git?
6. Should output go to `00_收件箱/` for review?
7. What does the user's assistant profile imply about tone, detail, and format?

If the answer affects correctness, ask a multiple-choice question with a recommended option. Do not ask just to satisfy process.

## Execution Plan

Use risk-based execution:

- Low risk: read-only checks, inbox scans, chat-only drafts, and clearly pending AI files can proceed directly.
- Medium risk: creating or editing ordinary work files should use a short plan, then proceed when intent is clear.
- High risk: deletion, overwrite, batch move, archive, long-term memory, tool install, or Git commit requires explicit confirmation.

For planned file changes, include:

- Files to read.
- Files to create or change.
- Whether output will be pending review.
- Which indexes may be updated after approval.
- Risks and assumptions.

## Output Rule

AI-authored deliverables that should become durable records are not formal records yet. Save them to `00_收件箱/` with a pending-review header unless the user explicitly asks for another location and accepts the review implications.

Do not create files for quick chat answers, throwaway rewrites, or one-off suggestions unless the user asks for a durable artifact.

## Judgment Rule

Use AI judgment and user preferences to decide what matters. Scripts may help list files or generate IDs, but they do not decide whether a material is important, whether a task is real, or whether an output is ready to archive.
