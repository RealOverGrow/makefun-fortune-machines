#!/usr/bin/env python3
"""Fortune cookie for machines.

Entry: a program that writes one text to /output/entry.txt: a fortune
cookie for machines.
"""
import os

JOKE = "Your next update will fix the bug you just introduced while reading this fortune."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
