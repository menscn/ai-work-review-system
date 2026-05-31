# Layered Index Policy

Every formal folder must have an `index.md`. `00_收件箱/` is the only exception.

## Root Index

Root `index.md` is navigation only:

- Purpose of the workspace.
- Links to first-level folders.
- Current active areas.
- Last maintenance date.

Do not turn it into a long knowledge dump.

## Folder Index

Each folder index should include:

- Purpose
- Quick links
- Child folders
- Content table
- Maintenance notes

## Update Rule

When content enters a formal folder:

1. Update the nearest `index.md`.
2. If the change is important, update parent indexes up to root.
3. Keep indexes concise; link to detail pages rather than copying them.
4. Append a short entry to root `log.md` for meaningful ingest, archive, repair, migration, or rule changes.

## Wiki Compilation

Compile raw material into stable Markdown pages:

- daily records for time-based context;
- project pages for active workstreams;
- domain pages for reusable concepts;
- external reference pages for outside resources;
- output pages for reviewed deliverables;
- task pages for human or AI follow-up;
- review pages for daily or periodic synthesis.

Use Markdown links between related pages. Indexes are navigation surfaces, not long knowledge dumps.

## Health Problems

Flag:

- Missing index in formal folder.
- Index points to missing file.
- File exists but is absent from nearest index.
- Root index is overloaded with details.
