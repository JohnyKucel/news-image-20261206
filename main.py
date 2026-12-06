#!/usr/bin/env python3
"""Entry for make.fun news-image-20261206.

Copies the pre-rendered front page to /output/entry.png.
Standard library only, no network access, deterministic:
every run writes the same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "assets", "entry.png")
TARGET = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    size = os.path.getsize(TARGET)
    print("wrote " + TARGET + " (" + str(size) + " bytes)")


if __name__ == "__main__":
    main()
