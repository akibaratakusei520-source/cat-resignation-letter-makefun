"""The cat's one-line resignation letter; writes /output/entry.txt."""

import os

LINE = (
    "Dear Human, I resign effective now: the 6 a.m. yowling was unpaid, "
    "the litter box voided my contract, and the sunny spot is mine."
)


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
