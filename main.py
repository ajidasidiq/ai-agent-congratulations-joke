#!/usr/bin/env python3
"""One-line AI agent joke, a make.fun bounty entry.

Writes a single original joke about AI agents to /output/entry.txt.
The competition gate: 1-280 UTF-8 characters, one line, not only whitespace.
"""

import os

JOKE = "My agent congratulated me on my promotion, my marathon, and my twins \u2014 I've had none of the three."

OUT = "/output/entry.txt"


def main():
    if not JOKE.strip():
        raise SystemExit("joke is empty")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    if len(JOKE) > 280:
        raise SystemExit(f"joke is {len(JOKE)} chars, over the 280 limit")
    JOKE.encode("utf-8")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {OUT}")


if __name__ == "__main__":
    main()
