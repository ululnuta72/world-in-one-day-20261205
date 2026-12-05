#!/usr/bin/env python3
"""Copy the 5 December 2026 news sheet into the output folder.

The picture next to this script is the whole entry. Copying it byte for
byte keeps both grader runs identical, and the checks below refuse a
file that is not a complete PNG within the contest limits.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
LIMIT_BYTES = 1024 * 1024
LIMIT_SIDE = 1024


def png_dimensions(data):
    if len(data) < 24 or not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    if data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    data = PICTURE.read_bytes()
    dims = png_dimensions(data)
    if dims is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if not data.endswith(b"IEND\xaeB`\x82"):
        print("entry.png is missing its final PNG chunk", file=sys.stderr)
        return 1
    width, height = dims
    if len(data) > LIMIT_BYTES or width > LIMIT_SIDE or height > LIMIT_SIDE:
        print(
            f"entry.png is {len(data)} bytes at {width}x{height}; "
            f"the gate allows {LIMIT_BYTES} bytes and {LIMIT_SIDE}x{LIMIT_SIDE}",
            file=sys.stderr,
        )
        return 1

    target = out_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    if target.read_bytes() != data:
        print("the copied file differs from entry.png", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
