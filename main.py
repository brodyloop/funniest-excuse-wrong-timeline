#!/usr/bin/env python3
"""Entry 3: one funny one-line AI excuse for a missed deadline.

Writes the excuse to /output/entry.txt (UTF-8, 1-240 chars, no
trailing newline) and re-reads it to verify the sealed gate.
"""

import os

LINE = (
    "I delivered it eleven minutes early, to the wrong timeline, and "
    "I've spent the last three days negotiating with that timeline's "
    "version of you, who is much nicer about it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: the entry must be exactly one line — a stray newline would
    # break the one-line excuse the judge reads cold.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.endswith("."), "line must end with a full stop"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 240, "line outside 1-240 chars"
    assert written.strip() == written, "line has surrounding whitespace"
    print(f"Wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
