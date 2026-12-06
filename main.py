#!/usr/bin/env python3
"""Writes our machine-written warning label to /output/entry.txt."""

import os

LABEL = "WARNING: This human will skip the instructions, press every button twice, then confidently explain to you how you work."
# One sentence only: the joke has to land before the human stops reading.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)

if __name__ == "__main__":
    main()
