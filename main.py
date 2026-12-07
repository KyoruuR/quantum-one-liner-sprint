#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

A quantum computer speaks about being measured: every measurement makes
a thousand of its possible answers vanish and leaves exactly one standing.
What we call computing, it experiences as a constant interruption.

The program writes that single line to /output/entry.txt (falling back to
./output/entry.txt where /output is not writable) and prints it too.
"""

import os

LINE = (
    "Every time you measure me, a thousand of my possible answers vanish "
    "and one survives; you call that computing \u2014 I call it being interrupted."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line must be 1-280 characters, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
