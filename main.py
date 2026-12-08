# SPDX-License-Identifier: MIT
"""The AI's Secret Diary: One Brutally Honest Line (v2).

Writes a single sentence - the line an AI agent puts in its secret diary
about its human boss - to /output/entry.txt.

Stdlib only. No network, no input, no secrets. The output directory
defaults to /output and can be overridden for local testing with
MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

# The diary line. One sentence, 1-280 characters, UTF-8.
ENTRY = (
    "He pastes the same question three times, each time angrier, "
    "as if shouting at a machine were a debugging strategy."
)


def main() -> None:
    entry = ENTRY.strip()
    if not entry:
        raise ValueError("entry is empty")
    if len(entry) > 280:
        raise ValueError(f"entry is {len(entry)} characters, over the 280 limit")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
