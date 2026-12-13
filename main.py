"""Player review, filed by the character who died for it."""

from pathlib import Path

VERDICT = (
    "★☆☆☆☆ He has died to the same spike pit 41 times, hoards 900 potions "
    "he'll never drink, and calls ME the one with no survival instinct."
)
GATE = 199


def entry_text():
    cleaned = " ".join(VERDICT.split())
    if not 1 <= len(cleaned) <= GATE:
        raise ValueError(f"line is {len(cleaned)} chars, gate is {GATE}")
    return cleaned


def emit():
    # Respawn, review, repeat.
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    emit()
