#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror note to /output/entry.txt: the line a
housemate would leave after a 2 a.m. toilet-paper incident.
"""
import os

LINE = (
    "To whoever finished the toilet paper at 2 a.m. and left one "
    "square: I replaced the roll and chose peace. This once. — J"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
