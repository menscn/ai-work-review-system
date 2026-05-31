#!/usr/bin/env python3
"""Scaffold and hand off an AI work review runtime workspace."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


ROOT_FOLDERS = [
    "00_收件箱",
    "10_每日记录",
    "20_项目",
    "30_领域",
    "40_外部资料",
    "50_输出物",
    "60_待办",
    "70_每日复盘",
    "80_技能与规则",
    "90_归档",
]

RULE_SUBFOLDERS = [
    "core",
    "workflows",
    "maintenance",
    "memory",
    "schemas",
    "checks",
    "migrations",
]


def read_template(skill_dir: Path, name: str) -> str:
    return (skill_dir / "schemas" / name).read_text(encoding="utf-8")


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def render_folder_index(template: str, title: str) -> str:
    return template.replace("{{TITLE}}", title)


def copy_reference(skill_dir: Path, target_root: Path, ref_name: str, destination: str) -> None:
    source = skill_dir / "references" / ref_name
    if source.exists():
        write_if_missing(target_root / destination, source.read_text(encoding="utf-8"))


def maybe_git(command: list[str], cwd: Path) -> tuple[int, str]:
    try:
        completed = subprocess.run(command, cwd=str(cwd), text=True, capture_output=True, check=False)
        return completed.returncode, (completed.stdout + completed.stderr).strip()
    except FileNotFoundError:
        return 127, "git not found"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", type=Path, help="Runtime workspace directory to create")
    parser.add_argument("--skill-dir", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--init-git", action="store_true", help="Initialize Git after creating files")
    parser.add_argument("--commit", action="store_true", help="Create initial commit; use only after user approval")
    parser.add_argument("--yes-i-have-user-approval", action="store_true", help="Required with --commit")
    args = parser.parse_args()

    target = args.target.resolve()
    skill_dir = args.skill_dir.resolve()
    target.mkdir(parents=True, exist_ok=True)

    created: list[str] = []
    root_index = read_template(skill_dir, "root-index.md.template")
    folder_index = read_template(skill_dir, "folder-index.md.template")

    if write_if_missing(target / "AGENTS.md", read_template(skill_dir, "AGENTS.md.template")):
        created.append("AGENTS.md")
    if write_if_missing(target / "index.md", root_index):
        created.append("index.md")
    if write_if_missing(target / "log.md", read_template(skill_dir, "log.md.template")):
        created.append("log.md")

    for folder in ROOT_FOLDERS:
        folder_path = target / folder
        folder_path.mkdir(exist_ok=True)
        if folder != "00_收件箱":
            if write_if_missing(folder_path / "index.md", render_folder_index(folder_index, folder)):
                created.append(f"{folder}/index.md")

    rules = target / "80_技能与规则"
    for sub in RULE_SUBFOLDERS:
        (rules / sub).mkdir(parents=True, exist_ok=True)
        write_if_missing(rules / sub / "index.md", render_folder_index(folder_index, sub))
    write_if_missing(rules / "system-version.md", "# System Version\n\nversion: 1.0.0\n")
    write_if_missing(rules / "memory" / "assistant-profile.md", read_template(skill_dir, "assistant-profile.md.template"))
    write_if_missing(rules / "memory" / "user-preferences.md", "# User Preferences\n\n- 待补充\n")
    write_if_missing(rules / "memory" / "recurring-patterns.md", "# Recurring Patterns\n\n- 待补充\n")

    for template in (skill_dir / "schemas").glob("*.template"):
        shutil.copy2(template, rules / "schemas" / template.name)

    mappings = {
        "inbox-policy.md": "core/inbox-policy.md",
        "ai-output-review-gate.md": "core/ai-output-review-gate.md",
        "layered-index-policy.md": "core/layered-index-policy.md",
        "git-setup-and-audit.md": "core/git-setup-and-audit.md",
        "bootstrap-system.md": "workflows/bootstrap-system.md",
        "daily-close-review.md": "workflows/daily-close-review.md",
        "ingest-source.md": "workflows/ingest-source.md",
        "query-wiki.md": "workflows/query-wiki.md",
        "lint-wiki.md": "workflows/lint-wiki.md",
        "task-execution.md": "workflows/task-execution.md",
        "todo-engine.md": "workflows/todo-engine.md",
        "self-improvement.md": "workflows/self-improvement.md",
        "maintenance-compass.md": "maintenance/maintenance-compass.md",
        "archive-and-cleanup-policy.md": "maintenance/archive-and-cleanup-policy.md",
        "ai-opportunity-scan.md": "maintenance/ai-opportunity-scan.md",
        "quality-checks.md": "checks/quality-checks.md",
        "skill-routing.md": "core/skill-routing.md",
        "personalization-onboarding.md": "workflows/personalization-onboarding.md",
        "usage-scenarios.md": "workflows/usage-scenarios.md",
        "handoff-and-deactivation.md": "core/handoff-and-deactivation.md",
    }
    for ref, dest in mappings.items():
        copy_reference(skill_dir, target, ref, f"80_技能与规则/{dest}")

    git_result = ""
    if args.init_git:
        code, output = maybe_git(["git", "init"], target)
        git_result += f"git init: {code} {output}\n"
        if code == 0:
            maybe_git(["git", "branch", "-M", "main"], target)
        if args.commit:
            if not args.yes_i_have_user_approval:
                git_result += "git commit: refused; pass --yes-i-have-user-approval after explicit user confirmation\n"
            else:
                maybe_git(["git", "add", "."], target)
                code, output = maybe_git(["git", "commit", "-m", "init: create AI work review system"], target)
                git_result += f"git commit: {code} {output}\n"

    print(f"Workspace: {target}")
    print(f"Created files: {len(created)}")
    for item in created:
        print(f"- {item}")
    if git_result:
        print(git_result.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
