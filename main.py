"""Deliver the front-page image for the 3 December 2026 news bounty.

The entry is the image itself: entry.png, a newspaper front page summing
up Thursday 3 December 2026 in six stories. This program only delivers it,
byte for byte, to the grader's output directory, after checking it is a
whole PNG inside the competition's size caps.

Standard library only, deterministic, no network, no environment secrets:
the same input bytes always produce the same output bytes.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIMENSION = 1024


def repo_dir():
    """The directory holding this repository (and entry.png)."""
    return os.environ.get("MAKEFUN_BOT_DIR", ".")


def output_dir():
    """The directory the grader wants entry.png written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def read_png_size(path):
    """Return (width, height) after checking the PNG signature and IHDR."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    # The run is deliberately boring: same input, same output, every time.
    # The grader runs this twice and requires byte-identical results.
    source = os.path.join(repo_dir(), "entry.png")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1048576 cap" % size)
    width, height = read_png_size(source)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("entry.png is %dx%d, over the 1024 cap" % (width, height))
    os.makedirs(output_dir(), exist_ok=True)
    destination = os.path.join(output_dir(), "entry.png")
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
