#!/usr/bin/env python3
"""Funniest error message for real life — entry 2b.

Writes one error message to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: exactly 1 sentence, at most 25 words, at most 180 characters.
"""

import os

TEXT = "Error DOOR_0x01: your keys are inside, the door is locked, and your phone just hit 2%."


def check_gate(text):
    """Sealed-scorer gate: 1 sentence, at most 25 words, 1-180 chars."""
    sentences = sum(text.count(m) for m in ".!?")
    assert sentences == 1, "must be exactly 1 sentence"
    assert len(text.split()) <= 25, "must be at most 25 words"
    assert 1 <= len(text) <= 180, "must be 1-180 characters"
    assert text.strip() == text, "no leading/trailing whitespace"


def main():
    check_gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
