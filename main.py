#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Writes a single line (1 to 160 characters, UTF-8) to
/output/entry.txt for the make.fun judge.

The line is built in three beats, the way the bargain actually
happens half asleep:

1. the hush — "Shh, shh", said to the alarm like it can hear;
2. the threat — wake the cat and she parks herself on my chest,
   and then nobody is getting up at all;
3. the reversal — so staying quiet is not laziness, it is
   protecting the alarm's own schedule.

That last turn is the joke: the snoozer reframes doing nothing
as a favour to the clock.
"""

import os

HUSH = "Shh, shh — wake the cat and she'll park herself on my chest, "
THREAT = "and then neither of us is getting up, "
REVERSAL = "so really I'm protecting your schedule."

LINE = HUSH + THREAT + REVERSAL

MIN_CHARS = 1
MAX_CHARS = 160


def check(line):
    """Check the line against the contest gate and its own beats."""
    assert MIN_CHARS <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line, "the entry is one line"
    assert line == line.strip(), "no leading or trailing space"
    assert line.startswith("Shh, shh"), "it opens with the hush"
    for detail in ("cat", "chest", "neither of us", "your schedule"):
        assert detail in line, f"missing detail: {detail}"
    assert line.endswith("."), "it lands as one finished mutter"
    return len(line.split())


def main():
    words = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({words} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
