#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: a test that already passes
before the change cannot prove the change fixed anything. It encodes the
red-green discipline as a pasteable instruction for CLAUDE.md, and it closes
the loop twice -- the test must fail first (so it can detect the bug) and
run once more after passing (so a flaky pass cannot stand in for a fix).
"""

import os

SENTENCE = (
    "A test that passes before your change proves nothing: "
    "make it fail first, then make it pass, then run it once more."
)


def main() -> None:
    if not (1 <= len(SENTENCE) <= 200):
        raise ValueError(
            "sentence must be 1-200 characters, got %d" % len(SENTENCE)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    print("characters: %d" % len(SENTENCE))


if __name__ == "__main__":
    main()
