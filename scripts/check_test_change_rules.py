#!/usr/bin/env python3
"""Fail when ponytail and evidence-gate test-change rules drift.

v0.3 shipped conflicting writer-test rules in these two skills. Both files
must keep the same writer bullets, and coopus-ponytail must quote a sentence
that still exists in its own body.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PONYTAIL = ROOT / "skills" / "coopus-ponytail" / "SKILL.md"
GATE = ROOT / "skills" / "coopus-evidence-gate" / "SKILL.md"

SHARED_BULLETS = [
    "The writer may add new tests.",
    "The writer may update a test only when it became invalid because the approved requirements changed.",
    "The writer must never delete a test, skip it, or loosen an assertion or condition to make it pass.",
    "If a test fails and the requirement did not change, fix the code, not the test.",
    "If unsure whether the requirement changed, stop and ask.",
    "List every test change in the reply: `Test change: <test>, <added | updated>, <reason>`.",
]

BODY_SENTENCE = (
    "finish every part the task needs, including the callers, tests and fixtures your change breaks"
)
QUOTE_LINE = f'"{BODY_SENTENCE}" means:'
STALE_QUOTE = '"Finish the tests your change breaks" means:'
TEST_CHANGES_HEADING = "## Test changes (coopus)"


def main() -> int:
    errors = []
    ponytail = PONYTAIL.read_text(encoding="utf-8")
    gate = GATE.read_text(encoding="utf-8")

    if TEST_CHANGES_HEADING not in ponytail:
        errors.append(
            f"{PONYTAIL}: missing {TEST_CHANGES_HEADING!r}. "
            "Keep that section; it quotes the body sentence."
        )
        body_before_quote = ponytail
    else:
        body_before_quote = ponytail.split(TEST_CHANGES_HEADING, 1)[0]

    if BODY_SENTENCE not in body_before_quote:
        errors.append(
            f"{PONYTAIL}: missing body sentence {BODY_SENTENCE!r} above {TEST_CHANGES_HEADING}. "
            "Keep that sentence; the Test changes section quotes it."
        )
    if QUOTE_LINE not in ponytail:
        errors.append(
            f"{PONYTAIL}: Test changes must quote the body sentence as {QUOTE_LINE!r}."
        )
    if STALE_QUOTE in ponytail:
        errors.append(
            f"{PONYTAIL}: stale quote {STALE_QUOTE!r} is not in the skill body. "
            f"Use {QUOTE_LINE!r}."
        )

    for bullet in SHARED_BULLETS:
        if bullet not in ponytail:
            errors.append(f"{PONYTAIL}: missing shared test-change rule: {bullet}")
        if bullet not in gate:
            errors.append(f"{GATE}: missing shared test-change rule: {bullet}")

    if errors:
        print("Test-change rules drifted. Restore the shared bullets in both skills.")
        for error in errors:
            print(f"  {error}")
        return 1
    print("Test-change rules match in coopus-ponytail and coopus-evidence-gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
