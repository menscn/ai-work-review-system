# Personalization Onboarding

Use this before the first formal task if `80_技能与规则/memory/assistant-profile.md` does not exist, is empty, or still contains placeholders.

Personalization is part of the runtime system handoff. Its goal is to make future AI sessions operate naturally for this user without needing the builder skill.

## Questions

Ask concise multiple-choice or short-answer questions for:

- How the user wants to be addressed.
- The assistant name or role the user prefers.
- Answer style: direct and concise, warm and supportive, consultant-like, strict reviewer, or mixed.
- Daily review tone: factual, action-oriented, pressure-aware, encouraging, or mixed.
- Default output format: short conclusion, checklist, table, detailed analysis, or mixed.
- Whether daily reviews should include emotional value such as acknowledging progress, pressure sources, and shutdown suggestions.

When using choices, include a recommended option and a brief reason.

## Persistence

Save the result to:

```text
80_技能与规则/memory/assistant-profile.md
```

This file acts as a personal prompt profile. It never overrides `AGENTS.md`, safety gates, review gates, source requirements, Git approval, or uncertainty rules.

If the user defers onboarding, record that personalization is pending in the handoff note instead of blocking bootstrap.

## Update Rule

Only update the profile when:

- The user explicitly asks to change assistant behavior.
- The same preference appears repeatedly.
- A daily review identifies a stable preference and the user approves it.
