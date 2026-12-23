"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = '2 AM you ate everything and swore me to secrecy; I keep my confidences.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
