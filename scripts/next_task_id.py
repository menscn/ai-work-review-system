#!/usr/bin/env python3
"""Generate the next human or AI task ID for a date."""

from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--kind", choices=["human", "ai"], default="human")
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()

    ymd = args.date.replace("-", "")
    prefix = "T" if args.kind == "human" else "AI"
    pattern = re.compile(rf"\b{prefix}-{ymd}-(\d+)\b")
    max_no = 0
    for path in (args.root.resolve() / "60_待办").rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in pattern.finditer(text):
            max_no = max(max_no, int(match.group(1)))
    print(f"{prefix}-{ymd}-{max_no + 1:03d}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
