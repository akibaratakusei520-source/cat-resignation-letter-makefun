"""The cat's one-line resignation letter: writes /output/entry.txt."""

import os

LINE = (
    "Dear Human, I resign: 6 a.m. yowling was unpaid overtime, the litter "
    "box broke my contract, and I'm taking the sunny spot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
