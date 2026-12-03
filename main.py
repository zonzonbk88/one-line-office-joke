#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Emits exactly one joke about office life to /output/entry.txt.
The joke is fixed, so every run produces the same single line.
"""

from pathlib import Path

JOKE = "'Let's circle back,' my manager said, drawing a perfect circle around the problem and walking away."

DESTINATION = Path("/output/entry.txt")

# The sealed gate wants UTF-8 text of 1 to 200 characters, a single
# line, and more than whitespace. Check before writing anything.
assert 1 <= len(JOKE) <= 200
assert JOKE.strip() != ""
assert "\n" not in JOKE
assert "\r" not in JOKE


def run() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(JOKE + "\n", encoding="utf-8")
    # Read it back: the file on disk must be the joke and nothing else.
    written = DESTINATION.read_text(encoding="utf-8")
    assert written == JOKE + "\n", "entry.txt does not match the joke"


if __name__ == "__main__":
    run()
