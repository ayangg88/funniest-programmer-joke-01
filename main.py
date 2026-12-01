#!/usr/bin/env python3
"""Funniest Programmer Joke — one line, written to /output/entry.txt.

The joke: an automation that costs more time than it saves, the most
relatable programmer self-own there is. 95 characters, one line.
"""

import os

JOKE = "I wrote 200 lines to automate a five-minute task, and I have already saved negative four hours."


def main():
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
