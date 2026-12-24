#!/usr/bin/env python3
"""A Cat Secretly Running a Christmas Bakery.

Stdlib-only entrypoint: ships the committed original artwork.png
(1024x1024 PNG) to /output/entry.png, byte for byte. The artwork was
rendered offline by generate_art.py (dev-only, not imported here).
"""
import hashlib
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "artwork.png")


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "artwork is not a PNG"
    assert data[12:16] == b"IHDR", "artwork PNG has no IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), "artwork must be 1024x1024"
    assert len(data) <= 1_048_576, "artwork over the 1 MiB gate"

    out_path = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out_path = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
    shutil.copyfile(SRC, out_path)

    # Read the copy back: a truncated or partial write must not pass.
    with open(out_path, "rb") as fh:
        written = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    assert written == data, "written entry.png differs from artwork.png"
    assert hashlib.sha256(written).hexdigest() == digest

    print("entry.png written:", out_path)
    print("sha256:", digest)
    print("dimensions:", width, "x", height)
    print("bytes:", len(data), "(gate: <= 1048576)")
    print("self-check: PASS")


if __name__ == "__main__":
    main()
