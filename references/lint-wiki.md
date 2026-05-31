# Lint Wiki

Use this runtime workflow to inspect the health of the local Markdown wiki.

## Goal

Find decay without treating mechanical tidiness as correctness.

## Checks

- Missing `index.md` outside `00_收件箱/`.
- Index links to missing files.
- Formal pages absent from nearest index.
- Important conclusions without source paths.
- AI outputs stuck in pending review.
- Duplicate pages for the same concept.
- Pages that are too large and should be split.
- Conflicting facts across pages.
- Stale waiting or blocked tasks.
- Raw source files that were modified or overwritten.
- Missing `log.md` entries for major ingest, archive, repair, migration, or rule changes.

## Process

1. Load `AGENTS.md`, root `index.md`, recent `log.md`, and relevant indexes.
2. Run structural scripts if useful, but treat script results as hints only.
3. Classify findings as `safe-auto`, `needs-choice`, `needs-approval`, or `manual-only`.
4. Propose fixes before editing formal records, moving files, deleting files, writing memory, or committing Git.
5. Append a lint entry to root `log.md` if the inspection produces a durable report or changes files.

## Output

Report:

- findings;
- recommended fixes;
- source paths;
- user decisions needed;
- risks and assumptions.
