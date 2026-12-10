"""Burned Its Last 1% Warning Me.

Writes one joke line about the moment a phone hits 1% battery
to /output/entry.txt.
"""

import os

LINE = "My phone burned its last 1% warning me it had 1% left."
# Written byte-exact: no trailing newline, so the file holds only the
# 54 characters of the joke and stays inside the 1-140 character gate.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
