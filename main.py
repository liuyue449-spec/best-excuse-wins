#!/usr/bin/env python3
"""Best Excuse Wins — v2.

Writes one short line: the funniest excuse for missing a deadline.

v2 adds, over v1:
  * $MAKEFUN_OUTPUT_DIR support (unset -> /output, the grader default);
  * format/length gate assertions matching the sealed scorer's gate
    (UTF-8 text, 1-140 characters, not only white space) plus the
    brief's own shape (one sentence, one line).
"""

import os

EXCUSE = (
    "I finished it on time, then my cat walked across the keyboard "
    "and submitted a forty-page essay about birds instead."
)

MAX_CHARS = 140


def gate(text: str) -> str:
    """Enforce the entry gate before anything is written."""
    line = text.strip()
    assert line, "excuse must not be empty or only white space"
    assert "\n" not in line and "\r" not in line, "excuse must be one line"
    assert len(line) <= MAX_CHARS, f"excuse is {len(line)} chars, over {MAX_CHARS}"
    # One sentence: exactly one sentence-ending mark, at the very end.
    endings = sum(line.count(mark) for mark in ".!?")
    assert endings == 1 and line[-1] in ".!?", "excuse must be a single sentence"
    line.encode("utf-8")  # must be encodable UTF-8 text
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    line = gate(EXCUSE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
