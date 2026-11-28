#!/usr/bin/env python3
"""Grader entry point for the 27 November 2026 news-image bounty.

The front-page picture is drawn in advance by generate.py and kept
at assets/entry.png. Grading runs this file with the repository
mounted read-only and expects the finished picture to appear in
the output directory named by MAKEFUN_OUTPUT_DIR. So this runner
does one small, reliable thing: copy the stored picture there.
No drawing happens at grade time, which keeps every graded run
byte-identical and free of image-library dependencies.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STORED_PICTURE = os.path.join(HERE, "assets", "entry.png")
DEFAULT_OUTPUT = "/output"


def output_directory():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else DEFAULT_OUTPUT


def main():
    target_dir = output_directory()
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.png")
    shutil.copyfile(STORED_PICTURE, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
