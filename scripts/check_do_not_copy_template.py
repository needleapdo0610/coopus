#!/usr/bin/env python3
"""Fail when templates/do-not-copy.md ships sample table rows.

Copy templates/do-not-copy.md to docs/do-not-copy.md. The copy must start
empty. A sample path becomes a fake do-not-copy entry in the consumer repo.
"""

from pathlib import Path
import sys

TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "do-not-copy.md"
HEADER = "| Path | Why not | Use instead |"
SEPARATOR_PREFIX = "|---"


def data_rows(text: str) -> list[str]:
    rows = []
    in_table = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped == HEADER:
            in_table = True
            continue
        if not in_table:
            continue
        if not stripped.startswith("|"):
            break
        if stripped.startswith(SEPARATOR_PREFIX):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if any(cells):
            rows.append(stripped)
    return rows


def main() -> int:
    if not TEMPLATE.is_file():
        print(f"{TEMPLATE}: missing. Keep the empty starter list at this path.")
        return 1
    text = TEMPLATE.read_text(encoding="utf-8")
    if HEADER not in text:
        print(
            f"{TEMPLATE}: missing table header {HEADER!r}. "
            "Keep the Path / Why not / Use instead table."
        )
        return 1
    rows = data_rows(text)
    if rows:
        print(
            f"{TEMPLATE}: starter list must have no data rows. "
            "Delete sample paths; consumer repos add real cases after review."
        )
        for row in rows:
            print(f"  {row}")
        return 1
    print(f"{TEMPLATE}: empty starter list")
    return 0


if __name__ == "__main__":
    sys.exit(main())
