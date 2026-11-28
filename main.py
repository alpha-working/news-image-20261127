#!/usr/bin/env python3
"""Copy the finished 27 November 2026 world-news image to /output/entry.png.

The image (entry.png, 1024x1024) sums up Friday 27 November 2026 in 40
stories across 11 regions and 23 fields. See NEWS_BRIEF.md for the
story list, sources and date-check exclusions. The copy is byte-exact,
so two runs write identical bytes, and nothing is written beside the
source file.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Byte-exact copy: the submitted image is the deliverable, so the
    # program only places it in /output unchanged on every run.
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
