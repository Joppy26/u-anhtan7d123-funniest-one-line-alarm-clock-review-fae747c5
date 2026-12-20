#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review - make.fun entry.

Line choice: the review is anchored to this exact clock through three
concrete details, its snooze button, its nine-minute snooze interval,
and its 6:30 shriek. The twist casts the clock as a loan shark selling
nine-minute lies on credit, so the alarm becomes the collector and the
punchline lands on the last word. "Five stars:" opens it as a review,
not a general morning gripe, and there is no stock Monday joke in it.
"""

import os
from pathlib import Path

LINE = (
    "Five stars: a loan shark with a snooze button; nine-minute lies, "
    "collected in one 6:30 shriek."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 139, f"entry length out of range: {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
