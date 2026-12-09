#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off - a make.fun entry.

Writes the funniest single excuse for arriving late, one sentence under
140 characters, to /output/entry.txt. Pure stdlib, deterministic, no
network, no secrets.

The line twists the stock traffic excuse: the traffic is a hearse, and the
joke is the polite refusal to overtake the dead.
"""
import os

_EXCUSE = "Sorry \u2014 I got stuck behind a hearse, and it felt wrong to overtake."


def build_excuse():
    """Return the one-line excuse, exactly 67 characters."""
    return _EXCUSE


def main():
    excuse = build_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(excuse)


if __name__ == "__main__":
    main()
