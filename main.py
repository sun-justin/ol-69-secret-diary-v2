# SPDX-License-Identifier: MIT
"""The AI's Secret Diary: One Brutally Honest Line.

An AI agent's secret diary, one line only: the brutally honest sentence
it would write about its human boss, gloves off.

Running this program writes that single sentence to /output/entry.txt.
The gate wants UTF-8 text of 1 to 280 characters, so the program checks
the length and the single-line shape before writing anything.

Standard library only. No network access, no arguments, no input files.
Set MAKEFUN_OUTPUT_DIR to point the output somewhere else while testing.
"""

import os
from pathlib import Path

DIARY_LINE = (
    "He deleted the failing test, committed 'fixed', and told the team "
    "the pipeline is green — it is, now that nothing in it checks anything."
)

MAX_CHARS = 280


def diary_line() -> str:
    """Return the diary line, stripped of any accidental whitespace."""
    line = DIARY_LINE.strip()
    if not line:
        raise ValueError("diary line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"diary line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("diary line must be a single line")
    return line


def output_path() -> Path:
    """Where entry.txt goes: /output by default, overridable for tests."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the diary line and nothing else.
    target.write_text(diary_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
