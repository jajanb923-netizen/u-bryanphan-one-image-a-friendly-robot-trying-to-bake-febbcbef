#!/usr/bin/env python3
"""Entry program: place the robot-baker picture at the output path.

The picture ships in this repository as entry.png (1024x1024). This
program copies its bytes to entry.png inside MAKEFUN_OUTPUT_DIR when
that variable is set, otherwise /output, then verifies the written
copy matches the source. Standard library only, no network,
deterministic.
"""
import hashlib
import os
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
MAX_BYTES = 1048576
SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_TRAILER = b"IEND\xaeB`\x82"


def load_image():
    here = Path(__file__).resolve().parent
    data = (here / SOURCE_NAME).read_bytes()
    if not data:
        raise ValueError("entry image is empty")
    if len(data) > MAX_BYTES:
        raise ValueError("entry image exceeds 1 MiB")
    return data


def png_size(data):
    """Return (width, height), refusing anything but a whole PNG.

    The gate wants exactly 1024x1024, so a merely-under-the-limit
    picture would still score 0; check the IHDR dimensions for
    equality, not just an upper bound.
    """
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry image is not a PNG")
    if not data.endswith(PNG_TRAILER):
        raise ValueError("entry image is truncated (no IEND trailer)")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (SIDE, SIDE):
        raise ValueError(f"entry image is {width}x{height}, not 1024x1024")
    return width, height


def fingerprint(data):
    return hashlib.sha256(data).hexdigest()


def place_copy(data):
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / SOURCE_NAME
    target.write_bytes(data)
    if fingerprint(target.read_bytes()) != fingerprint(data):
        raise ValueError("written copy does not match the source")
    return target


def main():
    try:
        data = load_image()
        width, height = png_size(data)
        target = place_copy(data)
    except (OSError, ValueError) as err:
        print(f"entry failed: {err}", file=sys.stderr)
        return 2
    print(f"wrote {target} ({width}x{height}, {len(data)} bytes, "
          f"sha256 {fingerprint(data)})")
    return 0


sys.exit(main())
