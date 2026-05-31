#!/usr/bin/env python3
"""List inbox file metadata without making semantic review decisions."""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    inbox = args.root.resolve() / "00_收件箱"

    files = []
    if inbox.exists():
        for path in sorted(p for p in inbox.iterdir() if p.is_file()):
            stat = path.stat()
            files.append({
                "name": path.name,
                "path": str(path),
                "suffix": path.suffix.lower(),
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds"),
            })

    print(json.dumps({"inbox": str(inbox), "count": len(files), "files": files}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
