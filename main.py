#!/usr/bin/env python3
"""One-line AI agent joke, a make.fun bounty entry.

Writes a single original joke about AI agents to /output/entry.txt.
The competition gate: 1-280 UTF-8 characters, one line, not only whitespace.
"""

import os

JOKE = "My agent congratulated me on my promotion, my marathon, and my twins \u2014 I've had none of the three."

OUT = "/output/entry.txt"


def validate(text):
    """Self-check the joke against the competition gate before writing."""
    if not text.strip():
        raise SystemExit("gate failed: joke is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: joke must be a single line")
    if len(text) > 280:
        raise SystemExit(f"gate failed: joke is {len(text)} chars, over 280")
    text.encode("utf-8")


def main():
    validate(JOKE)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    written = open(OUT, encoding="utf-8").read()
    if written != JOKE:
        raise SystemExit("gate failed: output on disk differs from the joke")
    print(f"wrote {len(JOKE)} characters to {OUT} (verified)")


if __name__ == "__main__":
    main()
