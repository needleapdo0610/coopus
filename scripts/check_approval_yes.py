#!/usr/bin/env python3
"""Fail when grill can skip the explicit yes required by coopus.

v0.4 added the Reply-yes approval rule to skills/coopus/SKILL.md only.
Direct coopus-grill use must use the same sentence.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = 'Reply yes and I\'ll start'
FILES = [
    ROOT / "skills" / "coopus" / "SKILL.md",
    ROOT / "skills" / "coopus-grill" / "SKILL.md",
]


def main() -> int:
    missing = [path for path in FILES if REQUIRED not in path.read_text(encoding="utf-8")]
    if missing:
        print(
            f"Missing {REQUIRED!r}. "
            "Put the v0.4 approval sentence in both coopus and coopus-grill."
        )
        for path in missing:
            print(f"  {path}")
        return 1
    print("coopus and coopus-grill both require an explicit yes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
