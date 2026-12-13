"""A game character reviews the player controlling them."""

import os

ENTRY = "★☆☆☆☆ He has died to the same spike pit 41 times, hoards 900 potions he'll never drink, and calls ME the one with no survival instinct."
MAX_CHARS = 199  # the gate accepts 1..199 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
