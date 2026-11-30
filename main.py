#!/usr/bin/env python3
"""Write the cute dog picture to /output/entry.png.

The picture is drawn with PIL and bundled in this repository as
entry.png. The program copies it deterministically to
/output/entry.png and checks the copy's size and dimensions against
the published gate: a whole PNG of at most 1 MiB and 1024 by 1024
pixels. Two runs produce the same file, so the grading sandbox sees
the same entry twice.

The picture is a cartoon dog face of the entrant's own making: big
eyes, floppy ears, a pink tongue out, two paws at the bottom, on a
warm cream background. No caption, no text in the image.
"""

import os
import shutil

from PIL import Image

# Gate published in the competition rules.
MAX_BYTES = 1_048_576
MAX_WIDTH, MAX_HEIGHT = 1024, 1024


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over 1 MiB")
    if os.path.getsize(source) != size:
        raise ValueError("copied entry.png differs from the bundled one")
    # 13,663 bytes, 1024 by 1024: inside the gate.
    with Image.open(target) as image:
        if image.size != (MAX_WIDTH, MAX_HEIGHT):
            raise ValueError(f"entry.png is {image.size}, not 1024x1024")


if __name__ == "__main__":
    main()
