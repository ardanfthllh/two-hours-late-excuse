#!/usr/bin/env python3
"""Write one two-hours-late excuse text (dream-me took the meeting notes)."""

import os
from pathlib import Path


ENTRY = (
    "Boss, sorry\u2014dream-me attended our 9am meeting and took great notes, "
    "so real-me slept through it. Sprinting in now; please don't fire either of us."
)


def main() -> None:
    input_dir = Path(os.environ.get("INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    _ = input_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
