#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes the single apology line to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

LINE = "Sorry I fixed the wrong bug; the app still crashes, but now it remembers where you were when it did."

# This bounty's gate: entry.txt must hold 1-200 characters of non-blank UTF-8.
GATE_MAX = 200
if len(LINE) < 1 or len(LINE) > GATE_MAX or not LINE.strip():
    raise SystemExit("line outside the 1-200 gate; refusing to write")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
