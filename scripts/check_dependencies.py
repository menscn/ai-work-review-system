#!/usr/bin/env python3
"""Check local dependencies for the AI work review system."""

from __future__ import annotations

import json
import shutil
import subprocess


def git_config(key: str) -> str | None:
    try:
        result = subprocess.run(["git", "config", "--global", key], text=True, capture_output=True, check=False)
    except FileNotFoundError:
        return None
    value = result.stdout.strip()
    return value or None


def main() -> int:
    git_path = shutil.which("git")
    data = {
        "git": {
            "installed": bool(git_path),
            "path": git_path,
            "user.name": git_config("user.name") if git_path else None,
            "user.email": git_config("user.email") if git_path else None,
            "init.defaultBranch": git_config("init.defaultBranch") if git_path else None,
        }
    }
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
