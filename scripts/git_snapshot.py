#!/usr/bin/env python3
"""Inspect Git state or create an approved commit."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


DEFAULT_EXCLUDED_PATHS = ["00_收件箱"]


def run_git(args: list[str], cwd: Path) -> tuple[int, str]:
    try:
        result = subprocess.run(["git", *args], cwd=str(cwd), text=True, capture_output=True, check=False)
    except FileNotFoundError:
        return 127, "git not found"
    return result.returncode, (result.stdout + result.stderr).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--commit-message", help="Commit message; use only after user approval")
    parser.add_argument("--yes-i-have-user-approval", action="store_true", help="Required before creating a commit")
    parser.add_argument("--include-inbox", action="store_true", help="Allow committing reviewed inbox files")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be staged without committing")
    args = parser.parse_args()
    root = args.root.resolve()

    code, status = run_git(["status", "--short"], root)
    print(f"git status ({code}):")
    print(status or "clean")
    if args.commit_message:
        if not args.yes_i_have_user_approval:
            print("refusing commit: pass --yes-i-have-user-approval after explicit user confirmation")
            return 2
        add_args = ["add", "."]
        if not args.include_inbox:
            add_args.extend([":(exclude)" + path for path in DEFAULT_EXCLUDED_PATHS])
        if args.dry_run:
            code, output = run_git([*add_args, "--dry-run"], root)
            print(f"git add dry-run ({code}):")
            print(output or "nothing to stage")
            return code
        code, output = run_git(add_args, root)
        if code != 0:
            print(f"git add ({code}):")
            print(output)
            return code
        code, output = run_git(["commit", "-m", args.commit_message], root)
        print(f"git commit ({code}):")
        print(output)
        return code
    return 0 if code == 0 else code


if __name__ == "__main__":
    raise SystemExit(main())
