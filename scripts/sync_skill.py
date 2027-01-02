#!/usr/bin/env python3
"""Synchronize generated TASKGUARD skill copies from taskguard/SKILL.md."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "taskguard" / "SKILL.md"
TARGETS = (
    ROOT / "SKILL.md",
    ROOT / "skills" / "taskguard" / "SKILL.md",
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if generated copies differ; do not write files",
    )
    args = parser.parse_args()

    if not SOURCE.is_file():
        print(f"Canonical skill file not found: {SOURCE}", file=sys.stderr)
        return 2

    source_text = SOURCE.read_text(encoding="utf-8")
    mismatches: list[Path] = []

    for target in TARGETS:
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != source_text:
                mismatches.append(target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source_text, encoding="utf-8", newline="\n")
            print(f"Updated {target.relative_to(ROOT)}")

    if args.check and mismatches:
        for path in mismatches:
            print(f"Out of date: {path.relative_to(ROOT)}", file=sys.stderr)
        print("Run: python scripts/sync_skill.py", file=sys.stderr)
        return 1

    if args.check:
        print("All generated TASKGUARD skill copies match the canonical file.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
