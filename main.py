#!/usr/bin/env python3
"""LOOP-LOCK: a repeatable AI Shorts formula (Best AI Shorts Formula bounty).

Writes the single formula text to /output/entry.txt. The text is 279
characters (Python len), ASCII only, inside the 1-280 gate. The program
validates the entry before writing (non-empty, non-blank, ASCII, 1-280
chars) and verifies the written file round-trips byte-identical.
"""
import os

ENTRY = (
    "LOOP-LOCK 0-2s alarm 6:00 wallet $12>$41, VO 'I slept; AI farmed. Win?' "
    "Caps: wordpop Anton, $/verbs yellow, low-3rd. "
    "2-8 2:00 swap;8-14 3:30 stake;14-26 5:00 gas fail;"
    "26-30 bal.+'2x tomorrow?' Rehook 8/14/20; end loops to alarm. "
    "Tools: GPT-4o/11Labs Adam/CapCut 1080x1920 30fps."
)


def main():
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY.isascii(), "entry must be ASCII"
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
