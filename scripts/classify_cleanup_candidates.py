#!/usr/bin/env python3
"""Find weak filename-based cleanup hints; never reviews or deletes files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


KEYWORDS = [
    "tmp",
    "temp",
    "草稿",
    "draft",
    "copy",
    "副本",
    "失败",
    "failed",
    "old",
    "backup",
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()

    candidates = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        lower = path.name.lower()
        matched = [kw for kw in KEYWORDS if kw in lower]
        if matched:
            candidates.append({
                "path": str(path),
                "reason": f"name contains {', '.join(matched)}",
                "action": "treat as a hint only; ask user before deletion",
            })

    print(json.dumps({"count": len(candidates), "candidates": candidates}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
