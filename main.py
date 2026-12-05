"""Publish the 5 December 2026 picture to the grader's output folder.

The PNG sitting beside this script is the entry itself. The script
verifies the file is a complete PNG inside the contest limits, then
writes an identical copy to the output directory so that both grader
runs produce the same bytes.
"""

from os import environ
from pathlib import Path
from sys import stderr

SOURCE = Path(__file__).absolute().parent / "entry.png"
MAX_SIZE = 1_048_576
MAX_EDGE = 1024


def fail(message):
    print(message, file=stderr)
    return 1


def run():
    blob = SOURCE.read_bytes()
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("entry.png: bad PNG signature")
    if blob[12:16] != b"IHDR":
        return fail("entry.png: missing IHDR chunk")
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    if not blob.endswith(b"IEND\xaeB`\x82"):
        return fail("entry.png: truncated PNG")
    if len(blob) > MAX_SIZE or width > MAX_EDGE or height > MAX_EDGE:
        return fail(f"entry.png: {len(blob)} bytes, {width}x{height}")
    dest_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    dest.write_bytes(blob)
    if dest.read_bytes() != blob:
        return fail("entry.png: copy mismatch")
    print(f"entry.png -> {dest} ({len(blob)} bytes, {width}x{height})")
    return 0


raise SystemExit(run())
