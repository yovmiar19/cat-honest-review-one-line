#!/usr/bin/env python3
"""One-line entry: a cat's honest review of its human."""

import os

LINE = "Warm laptop, cold attitude. He opens the door at 3am for my zoomies, then acts surprised I had zoomies at 3am."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
