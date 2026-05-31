# Query Wiki

Use this runtime workflow when answering questions from the local work wiki or when the user asks to continue from prior records.

## Goal

Answer from the compiled wiki and source-linked records while keeping facts, inferences, and uncertainty separate.

## Required Context

- `AGENTS.md`
- root `index.md`
- recent relevant entries in `log.md`
- nearest relevant folder `index.md`
- relevant project, domain, task, daily, review, or output pages

## Process

1. Find the smallest set of relevant indexes and pages.
2. Prefer source-linked wiki pages over memory or guesswork.
3. Distinguish:
   - facts supported by source paths;
   - inferences based on multiple records;
   - recommendations;
   - `待确认` items.
4. If the answer should become a durable record, save it to `00_收件箱/` as pending review or ask whether to save it.
5. If a durable answer is saved or formal pages are updated, append an entry to root `log.md`.

## Output Rules

- Cite local source paths for important claims.
- Do not turn uncertain information into facts.
- Do not read the entire wiki when indexes can narrow the search.
- Do not update long-term memory from one-off user wording unless the user confirms it is stable.
