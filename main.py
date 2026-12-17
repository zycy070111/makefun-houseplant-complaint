#!/usr/bin/env python3
"""Write a one-line text from a houseplant left unwatered for a week."""
import os
from pathlib import Path

LINE = (
    "Day 7 without water: I've named the dust, drafted my will, "
    "and the cactus is asking if you're okay."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    assert line and "\n" not in line, "must be exactly one non-empty line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    assert "Day 7" in line and "without water" in line
    # The cactus worrying is the punchline; guard it against edits.
    assert "cactus is asking if you're okay" in line


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)}/{MAX_CHARS} chars: {LINE}")


if __name__ == "__main__":
    main()
