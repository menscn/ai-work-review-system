# Daily Close Review

Trigger phrases include "我要下班了", "准备下班了", "下班前帮我复盘", "复盘今天", and "整理今天的工作".

This is a runtime workflow. After the system has been handed off, follow this file from inside the workspace instead of reusing the builder skill.

## Mandatory Load Before Plan

Before producing the daily review plan, load:

- `AGENTS.md`
- root `index.md`
- `60_待办/` and its nearest available monthly files
- `80_技能与规则/workflows/daily-close-review.md` if present
- relevant checklists under `80_技能与规则/checks/`
- `80_技能与规则/memory/assistant-profile.md` if present

If any file is missing, mention it in the plan and propose how to create or repair it.

## User-Facing Phases

1. Load rules and current state.
2. Scan Git changes and `00_收件箱/`.
3. Produce a concise daily review plan and ask approval only for file moves, formal record updates, archiving, cleanup, memory updates, or Git commits.
4. After approval, classify materials, extract events, decisions, tasks, risks, and knowledge.
5. Save durable review outputs to `00_收件箱/` as pending review.
6. Ask whether reviewed outputs can be archived.
7. Update formal folders and layered indexes only after review approval.
8. Identify tomorrow's human tasks and AI opportunities.
9. Run quality checks.
10. Ask before Git commit.

## Internal Checklist

- What changed today?
- Which inbox items are new or unreviewed?
- Which AI outputs are pending review?
- Which tasks changed status?
- Which decisions need source evidence?
- Which facts are uncertain?
- Which outputs are formal enough to archive?
- Which files are intermediate cleanup candidates?
- What can AI prepare tonight?
- What should be asked as multiple-choice clarification?
- What does the assistant profile imply about tone, pressure, and level of detail?

## Output

The review plan must be concise and include:

- Materials to read.
- Proposed operations.
- Expected output files.
- Items needing user confirmation.
- Git operation plan.

Do not perform the plan until approved.

## Human-Centered Judgment

Use the user's actual work context and preferences. Do not reduce the review to file scanning. A good review should distinguish:

- confirmed facts;
- inferred themes;
- decisions with evidence;
- open loops;
- emotional or workload signals if the assistant profile allows them;
- AI-preparable work for tomorrow.
