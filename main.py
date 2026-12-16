#!/usr/bin/env python3
"""Sofa Fluff Denial: write the entry picture to /output/entry.png.

The artwork is an original editorial cartoon created for this bounty:
a golden retriever sitting proudly in the crater of an exploded teal
sofa cushion, one paw raised in solemn denial, a wig and moustache of
cushion fluff stuck to its head, a scrap of cushion fabric dangling
from its mouth, and a speech bubble insisting "THE CUSHION STARTED IT."

The picture ships beside this file as artwork.jpg (1024x1024 JPEG,
which the gate accepts at the entry.png path). This program copies it
byte for byte to the output path, creating the folder when needed.
Set OUTPUT_PATH to write somewhere else for a local preview.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "artwork.jpg")
    target = os.environ.get("OUTPUT_PATH", "/output/entry.png")

    with open(source, "rb") as fh:
        data = fh.read()
    if len(data) < 3 or data[0] != 0xFF or data[1] != 0xD8:
        print("artwork.jpg is not a JPEG", file=sys.stderr)
        return 1
    if len(data) > 1024 * 1024:
        print("artwork.jpg is over the 1 MiB gate", file=sys.stderr)
        return 1
    if data[-2:] != b"\xff\xd9":
        print("artwork.jpg is truncated (no JPEG end marker)", file=sys.stderr)
        return 1

    folder = os.path.dirname(os.path.abspath(target))
    os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
