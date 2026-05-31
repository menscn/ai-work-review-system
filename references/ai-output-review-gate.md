# AI Output Review Gate

AI-authored deliverables that should become durable work records must enter `00_收件箱/` first.

Do not force ephemeral chat answers, quick rewrites, brainstorming snippets, or throwaway drafts into files unless the user asks to save them.

## File Naming

Use clear names such as:

```text
AI-待审-YYYYMMDD-每日复盘.md
AI-待审-YYYYMMDD-项目A方案草稿.md
AI-待审-YYYYMMDD-明日待办建议.md
```

## Header

Every pending output must start with:

```markdown
---
status: pending-review
created_at: YYYY-MM-DD HH:MM
source:
  - path-or-description
suggested_destination: 待确认
needs_user_confirmation: true
---
```

## Archive Gate

Before moving a pending output to a formal folder, ask whether the user has reviewed it unless they already explicitly confirmed review.

If approved:

- Move or copy to the formal destination.
- Update the nearest target `index.md`.
- Preserve source references.

If rejected or still uncertain:

- Leave it in `00_收件箱/`.
- Mark it as `revise-needed`, `rejected`, or `待确认` only with user approval.

## Durable Output Test

Use the pending-review gate when at least one condition is true:

- The output may be used as a source of truth later.
- The output contains tasks, decisions, project plans, meeting notes, or reusable knowledge.
- The output may be moved to `50_输出物/`, `60_待办/`, `70_每日复盘/`, or a project folder.
- The user asks to save, archive, review, track, or continue from it later.

## Judgment Rule

The review gate is a human trust boundary, not a formatting exercise. Decide whether something is durable by considering the user's intent, business impact, future reuse, and whether another person could rely on the content later. Scripts may help create headers or list files, but they do not decide readiness for formal archive.
