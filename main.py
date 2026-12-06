#!/usr/bin/env python3
"""One Line, 2027: a single bold sentence about AI in 2027.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, deterministic, no network, no file reads, no randomness.
"""
import os

SENTENCE = "By 31 December 2027, an AI agent will have a salary, a manager, and a performance review \u2014 and nobody in HR will find that strange."


def main():
    # Gate guard: the sealed scorer accepts 1-200 chars, one line, not blank.
    # Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(SENTENCE) <= 200, "sentence outside 1-200 char gate"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "sentence must be one line"
    assert SENTENCE.strip() != "", "sentence must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
