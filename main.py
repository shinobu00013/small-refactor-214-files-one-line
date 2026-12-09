#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

One line of commit-message comedy: the funniest commit message an AI
agent could write after its "small refactor" quietly touched 214 files.
Writes the line to /output/entry.txt (1-140 characters, UTF-8).

Structure: deadpan understatement ("small refactor") -> absurd diff
stat (214 files, +12,004/-12,003 lines) -> punchline (net +1 line, the
whole refactor moved twelve thousand lines to gain exactly one) ->
cheerful sign-off that admits nothing ("you're welcome"). The stat is
deliberate arithmetic, not random noise: 12,004 insertions minus 12,003
deletions is exactly +1, so the joke's punchline is checkable in the
numbers themselves. Every word earns its place; cutting any of them
weakens the line.
Length gate: the entry must be 1-140 characters; the program asserts
this before writing, so a too-long line fails loudly instead of
silently shipping an invalid entry.
"""

import os

LINE = "small refactor: 214 files, +12,004/-12,003 lines, net +1, you're welcome"


def main():
    # Enforce the bounty length gate (1-140 characters) before writing.
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside 1-140 gate"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
