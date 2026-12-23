"""make.fun entry: One Line From Your Suitcase After the Trip."""

import os

OUTPUT_PATH = "/output/entry.txt"
LINE = "Three weeks in cargo, sat on by a stranger's shoes, and you call it a vacation? Next trip, you carry me. Emotionally and literally."


def main() -> None:
    """Write the suitcase one-liner to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
