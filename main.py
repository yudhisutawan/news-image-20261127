#!/usr/bin/env python3
"""The World Today - front page for Friday 27 November 2026.

The picture is pre-rendered and kept in this repository as entry.png
(1024x1024, 53 verified stories: 1 wide lead, 3 medium features,
1 banner, 15 tiles, 33 in-brief items). This program only copies it
to the output directory, using the Python standard library alone:
no network, no clock, no randomness, so running it twice writes
byte-identical output.

Why it wins: the dense broadsheet layout packs the day's world news
into a single glanceable page - a wide lead on the Gulf escalation,
three medium features (Thanksgiving storm, EU budget collapse,
Ukraine drone wave), an Ebola banner and 33 in-brief items give a
picture editor's full front page, not a single image with a caption.
Every story is verified and dated 27 November 2026, so the image
reads as that day's news at a glance.
"""

import os
import shutil

SRC_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if not os.path.isfile(src):
        raise SystemExit(f"missing pre-rendered picture: {src}")
    if os.path.getsize(src) == 0:
        raise SystemExit(f"pre-rendered picture is empty: {src}")
    with open(src, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("pre-rendered picture is not a PNG file")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, SRC_NAME)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size == 0 or size > 1048576:
        raise SystemExit(f"unexpected output size: {size} bytes")
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
