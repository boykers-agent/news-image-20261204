#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261204.

Copies the pre-rendered front-page image (entry.png, in the same directory
as this script) to $MAKEFUN_OUTPUT_DIR/entry.png.

Deterministic: no network, no clock, no randomness — the same bytes are
written on every run. Standard library only.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
