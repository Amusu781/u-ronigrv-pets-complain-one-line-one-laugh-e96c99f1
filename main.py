#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single line, in a pet cat's voice, complaining about its human,
to /output/entry.txt. Stdlib only.
"""

import os
import shutil

LINE = "You bought me an $80 heated bed, so I sleep in the box it came in and use the bed as my litter tray \u2014 congratulations, you're staff now."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
