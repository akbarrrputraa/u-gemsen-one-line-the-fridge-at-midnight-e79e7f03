"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight hoping for a snack and found a "
    "timeline instead: Monday's optimism, Wednesday's denial, and a "
    "mystery sauce old enough to have memories of its own."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
