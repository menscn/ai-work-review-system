#!/usr/bin/env python3
"""Run a smoke validation for the skill package."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


SCRIPT_NAMES = [
    "bootstrap_workspace.py",
    "check_workspace.py",
    "scan_inbox.py",
    "next_task_id.py",
    "git_snapshot.py",
    "classify_cleanup_candidates.py",
    "check_dependencies.py",
]


def run(command: list[str], cwd: Path) -> tuple[int, str]:
    result = subprocess.run(command, cwd=str(cwd), text=True, capture_output=True, check=False)
    return result.returncode, (result.stdout + result.stderr).strip()


def require_ok(label: str, command: list[str], cwd: Path) -> str:
    code, output = run(command, cwd)
    if code != 0:
        raise RuntimeError(f"{label} failed ({code})\n{output}")
    return output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill-dir", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    skill_dir = args.skill_dir.resolve()
    scripts_dir = skill_dir / "scripts"

    compile_targets = [str(scripts_dir / name) for name in SCRIPT_NAMES]
    require_ok("py_compile", [sys.executable, "-m", "py_compile", *compile_targets], skill_dir)

    temp_root = Path(tempfile.mkdtemp(prefix="ai-work-review-system-"))
    try:
        workspace = temp_root / "workspace"
        require_ok("bootstrap", [sys.executable, str(scripts_dir / "bootstrap_workspace.py"), str(workspace)], skill_dir)
        require_ok("check workspace", [sys.executable, str(scripts_dir / "check_workspace.py"), str(workspace)], skill_dir)
        expected_runtime_files = [
            workspace / "AGENTS.md",
            workspace / "index.md",
            workspace / "log.md",
            workspace / "80_技能与规则" / "core" / "handoff-and-deactivation.md",
            workspace / "80_技能与规则" / "workflows" / "ingest-source.md",
            workspace / "80_技能与规则" / "workflows" / "query-wiki.md",
            workspace / "80_技能与规则" / "workflows" / "lint-wiki.md",
        ]
        for expected_file in expected_runtime_files:
            if not expected_file.exists():
                raise RuntimeError(f"runtime file missing: {expected_file}")
        agents_text = (workspace / "AGENTS.md").read_text(encoding="utf-8")
        if "builder skill" not in agents_text or "log.md" not in agents_text:
            raise RuntimeError("AGENTS.md does not describe builder handoff and log.md")
        require_ok("scan inbox", [sys.executable, str(scripts_dir / "scan_inbox.py"), str(workspace)], skill_dir)
        require_ok("next task id", [sys.executable, str(scripts_dir / "next_task_id.py"), str(workspace), "--date", "2026-05-31"], skill_dir)

        git_workspace = temp_root / "git-workspace"
        require_ok(
            "bootstrap with git",
            [sys.executable, str(scripts_dir / "bootstrap_workspace.py"), str(git_workspace), "--init-git"],
            skill_dir,
        )
        require_ok("check git workspace", [sys.executable, str(scripts_dir / "check_workspace.py"), str(git_workspace)], skill_dir)
        code, output = run(
            [sys.executable, str(scripts_dir / "git_snapshot.py"), str(git_workspace), "--commit-message", "test"],
            skill_dir,
        )
        if code != 2 or "refusing commit" not in output:
            raise RuntimeError(f"git approval gate failed ({code})\n{output}")
    finally:
        shutil.rmtree(temp_root, ignore_errors=True)
        shutil.rmtree(scripts_dir / "__pycache__", ignore_errors=True)

    print("skill validation ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
