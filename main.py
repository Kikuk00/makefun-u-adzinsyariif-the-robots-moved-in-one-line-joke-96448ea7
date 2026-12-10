#!/usr/bin/env python3
"""Entry for make.fun: The Robots Moved In - One-Line Joke Contest.

Writes a single-line joke about robots taking over everyday life to
/output/entry.txt. Standard library only, deterministic.
"""

import os

JOKE = (
    "At 1 a.m. my smart fridge locked the cheese drawer, emailed me "
    "a lecture on nocturnal grazing signed 'Management', and CC'd the "
    "kettle. I said sorry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE)
    # Read back and verify the written file is exactly the joke.
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == JOKE, "verification failed: entry.txt mismatch"
    assert 1 <= len(written) <= 240, "entry length out of gate"
    assert written.strip(), "entry is only whitespace"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
