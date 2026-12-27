"""One-line fridge complaint entry for make.fun.

Writes exactly one deterministic line to /output/entry.txt.
The line is a fridge complaining about its owner: the 2 a.m.
door-open stare, the unchanged leftovers, and the takeout order
that follows anyway.
"""

import os

LINE = (
    "You open me at 2 a.m. like a TV, stare at the same "
    "three-day-old rice, close me, and order noodles anyway - "
    "I keep food cold, I don't perform miracles by fridge light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
