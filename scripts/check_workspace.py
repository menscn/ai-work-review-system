#!/usr/bin/env python3
"""Validate runtime workspace structural invariants."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


IGNORED_DIR_NAMES = {
    ".git",
    ".idea",
    ".vscode",
    ".venv",
    "__pycache__",
    "node_modules",
}

FORMAL_FOLDERS = [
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


def is_ignored_dir(path: Path, root: Path) -> bool:
    relative_parts = path.relative_to(root).parts
    return any(part in IGNORED_DIR_NAMES or part.startswith(".") for part in relative_parts)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()

    problems: list[str] = []
    for required in ["AGENTS.md", "index.md", "log.md", "00_收件箱"]:
        if not (root / required).exists():
            problems.append(f"missing {required}")

    inbox = root / "00_收件箱"
    if (inbox / "index.md").exists():
        problems.append("00_收件箱 must not contain index.md")

    for folder in FORMAL_FOLDERS:
        folder_path = root / folder
        if not folder_path.exists():
            problems.append(f"missing {folder}")
        elif not (folder_path / "index.md").exists():
            problems.append(f"missing {folder}/index.md")

    for path in root.rglob("*"):
        if path.is_dir() and "00_收件箱" not in path.relative_to(root).parts:
            if path == root:
                continue
            if is_ignored_dir(path, root):
                continue
            if not (path / "index.md").exists():
                problems.append(f"directory without index.md: {path.relative_to(root)}")

    print(json.dumps({"root": str(root), "ok": not problems, "problems": problems}, ensure_ascii=False, indent=2))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
