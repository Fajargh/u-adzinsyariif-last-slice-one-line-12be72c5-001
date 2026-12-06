#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left
in the box that nobody took, to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run. No network.
"""

import os

LINE = (
    "Alone in this box so long, the fridge light and I are on "
    "first-name terms \u2014 it calls me Crust, and it's the only one "
    "who ever came back."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-140 characters of non-whitespace UTF-8 text.
    # Fail loudly instead of writing an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
