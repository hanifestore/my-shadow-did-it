#!/usr/bin/env python3
"""My Shadow Did It -- One Image: Dog Pretending It Never Touched
the Sofa Cushion.

A golden retriever sits bolt upright in the middle of exploded
sofa-cushion fluff, chin high, eyes serenely closed, front paws
placed perfectly together -- the portrait of a dog who has never
touched a cushion in his life. Behind him, cast huge on the
cream wall, his own shadow tells the truth: the same dog in
profile, jaws clamped on a cushion, shaking it apart with
stuffing flying.

The picture ships beside this program as image.jpg (a whole
1024x1024 JPEG, 289,935 bytes). This program checks it against
the gate -- digest, size, JPEG markers and dimensions -- and
copies it to /output/entry.png. Standard library only, no
network, fully deterministic: two runs write identical files.
Composition: comedic clarity first (the proud, innocent dog
against the shadow that confesses for him), expressive charm
second, visual storytelling third, editorial-cartoon craft last.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
WIDTH = 1024
HEIGHT = 1024
OUTPUT_PATH = "/output/entry.png"
EXPECTED_SHA256 = (
    "fa100eb21859ce5f140a7e567f1bdd4e15f7a17592de987076a4b120ab5a98ae"
)


def jpeg_dimensions(data):
    """Return (width, height) parsed from JPEG SOF markers, or None."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[i + 5:i + 7])[0]
            width = struct.unpack(">H", data[i + 7:i + 9])[0]
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seg_len < 2:
            return None
        i += 2 + seg_len
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "image.jpg"), "rb") as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        sys.exit("shipped picture digest mismatch")
    if not (0 < len(data) <= MAX_BYTES):
        sys.exit("picture exceeds the 1 MiB gate")
    if jpeg_dimensions(data) != (WIDTH, HEIGHT):
        sys.exit("picture is not a whole 1024x1024 JPEG")
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        sys.exit("picture is truncated")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
