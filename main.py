#!/usr/bin/env python3
"""Write the cute dog picture to /output/entry.png.

The picture is drawn with PIL and bundled in this repository as
entry.png. The program copies its bytes deterministically to
/output/entry.png and checks the copy against the published gate:
a whole PNG of at most 1 MiB and 1024 by 1024 pixels. Two runs
produce the same file, so the grading sandbox sees the same entry
twice.

Only the standard library is used: the PNG magic and the width and
height are read straight from the IHDR chunk, so the program runs
in the grader's plain python3.13 sandbox, which has no PIL.

The picture is a cartoon dog face of the entrant's own making: big
eyes, floppy ears, a pink tongue out, two paws at the bottom, on a
warm cream background. No caption, no text in the image.
"""

import hashlib
import os
import struct

# Gate published in the competition rules.
MAX_BYTES = 1_048_576
MAX_WIDTH, MAX_HEIGHT = 1024, 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(data: bytes) -> tuple:
    if data[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    width, height = read_png_size(data)
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over 1 MiB")
    if (width, height) != (MAX_WIDTH, MAX_HEIGHT):
        raise ValueError(f"entry.png is {width}x{height}, not 1024x1024")
    # 13,663 bytes, 1024 by 1024: inside the gate.
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    with open(target, "wb") as handle:
        handle.write(data)
    with open(target, "rb") as handle:
        copied = handle.read()
    if hashlib.md5(copied).hexdigest() != hashlib.md5(data).hexdigest():
        raise ValueError("copied entry.png differs from the bundled one")


if __name__ == "__main__":
    main()
