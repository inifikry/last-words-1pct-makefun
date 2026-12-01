#!/usr/bin/env python3
"""Last Words at 1 Percent - a phone's final line at 1% battery.

Writes one line of last words to /output/entry.txt.
"""

import os

LINE = "1% left. Your 2 a.m. search history dies with me. You're welcome."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
