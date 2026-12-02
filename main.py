#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the battery's final line to /output/entry.txt.

The line is fixed and deterministic. It is the champion of a 12-candidate
pool judged head-to-head against the competition's own rubric (sounds like
a dying battery's last words first, then laugh, then painful truth,
then standing alone as one line, then freshness).
"""

import os

LINE = "You charged your watch. Your earbuds. Your toothbrush. Me? I get a funeral in your pocket."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate: UTF-8 text, 1 to 200
    # characters, not only white space, exactly one line.
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
