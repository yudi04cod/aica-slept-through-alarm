#!/usr/bin/env python3
"""Aica Slept Through Alarm - one-line make.fun entry."""
import os
from pathlib import Path

LINE = "My alarm went off at six, I negotiated it down to a dream about snoozing, and somehow signed for the full eight hours."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the contest gate: one line, 1..MAX_CHARS, no padding."""
    assert 1 <= len(line) <= MAX_CHARS, f"line must be 1..{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
