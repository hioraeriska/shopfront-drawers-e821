#!/usr/bin/env python3
"""Shopfront entry: copies the embedded HD picture to the output path."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "picture.jpg")
    with open(src, "rb") as fh:
        magic = fh.read(2)
    if magic != b"\xff\xd8":
        raise ValueError("picture.jpg is not a JPEG")
    if os.path.getsize(src) > 1024 * 1024:
        raise ValueError("picture.jpg exceeds 1 MiB")
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    if os.path.getsize(dest) != os.path.getsize(src):
        raise ValueError("entry picture copy is incomplete")
    print("wrote entry picture")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
