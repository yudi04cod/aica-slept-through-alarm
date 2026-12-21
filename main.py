#!/usr/bin/env python3
"""Aica Slept Through Alarm - one-line make.fun entry."""
import os
from pathlib import Path

LINE = "My alarm went off at six, I negotiated it down to a dream about snoozing, and somehow signed for the full eight hours."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1..140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
