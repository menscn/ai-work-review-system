# Inbox Policy

`00_收件箱/` is the low-friction intake area.

## Invariants

- It has no `index.md`.
- It has no required subfolders.
- Bootstrap leaves it empty.
- It can contain user materials and AI outputs awaiting review.
- Files in it do not need index synchronization.
- User-provided source files are source of truth and must not be rewritten.
- AI-authored wiki pages are derived records, not replacements for raw source.

## Handling

When scanning inbox:

- List files, modification times, sizes, and likely types.
- Do not move or rename files until a plan is approved.
- Treat user-provided files as source materials.
- Treat AI-generated files with pending-review headers as unapproved outputs.
- Use AI judgment to understand content and user intent after scanning metadata.
- Do not treat script output as a review decision.
- If a source needs correction, create a supplemental note or ask for explicit confirmation before changing the source file.

## Review Status

If a file has no review status, infer cautiously and ask if needed.

Allowed statuses for AI outputs:

```text
pending-review
approved
revise-needed
rejected
delete-candidate
```

Status lives in the file header, not in an inbox index.

## Operating Principle

The inbox is a low-friction intake area, not a database queue. Keep it easy for the user to drop things in. Ask for confirmation only when classification affects formal records, deletion, archiving, or long-term memory.

When source material is compiled into the wiki, preserve the source path in the derived page and append the ingest operation to root `log.md`.
