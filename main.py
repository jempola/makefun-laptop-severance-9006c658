#!/usr/bin/env python3
"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

LINE = "At 1%, I'm taking your unsaved work with me. Call it severance."


def main() -> None:
    # Gate: one line, 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
