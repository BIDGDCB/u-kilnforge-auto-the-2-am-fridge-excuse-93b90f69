"""The 2 AM Fridge Excuse: one line, under 15 words.

The smart fridge knows exactly where the snacks went; it is
simply not saying. Writes /output/entry.txt.
"""
import os

# Fourteen words: the culprit, the hour, and the fridge's loyalty.
ENTRY = "You ate everything at 2 AM and swore me to secrecy; I keep confidences."


def main() -> None:
    """Write the fridge's excuse to the entry file."""
    assert len(ENTRY.split()) < 15, ENTRY.split()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
