#!/usr/bin/env python3
"""Honest restart popup, one line."""
from pathlib import Path

# Setup is the real notice; the flip: tabs restore, context does not.
ENTRY_LINE = (
    "Restart required. Your 40 tabs will be restored. "
    "Your train of thought will not."
)


def output_dir() -> Path:
    harness = Path("/output")
    return harness if harness.is_dir() else Path(__file__).resolve().parent / "output"


def main() -> None:
    assert "\n" not in ENTRY_LINE
    assert 1 <= len(ENTRY_LINE.encode("utf-8")) <= 199
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
