# Changelog

All notable changes to this project will be documented here.

This project uses a simple date-based changelog while the skill is still evolving from user feedback.

## 2026-05-31

### Added

- Initial public repository structure for `ai-work-review-system`.
- One-time builder skill for creating a self-running local Markdown LLM Wiki workspace.
- Runtime workspace scaffold with `AGENTS.md`, `index.md`, `log.md`, formal folders, rule folders, schemas, workflows, checks, and memory files.
- Runtime workflows for source ingest, wiki query, wiki lint, daily close review, task execution, task management, maintenance, archiving, personalization, and Git audit support.
- Validation script that bootstraps temporary workspaces and checks required runtime files.
- Bilingual README files with installation guidance, scenario tutorials, license terms, and support links.
- Non-commercial source-available license notice.

### Changed

- Reframed the skill as a one-time bootstrapper that can be deleted after handoff.
- Clarified raw source, compiled wiki, schema/rules, and append-only log layers.
- Strengthened source immutability and AI output review gate rules.
- Updated Git helper behavior to require explicit approval before committing.

### Validation

- `python scripts/validate_skill.py`
- `python -m py_compile scripts/*.py`
