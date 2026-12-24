#!/usr/bin/env python3
"""Noodle Moon Ramen — shopfront entry for make.fun.

Copies the bundled shopfront picture (600x800 portrait PNG) to
/output/entry.png. Pure standard library, no network, no input.
"""

import os
import shutil


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "shopfront.png")
    with open(src, "rb") as fh:
        head = fh.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise SystemExit("shopfront.png is not a PNG")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit("shopfront.png exceeds the 1 MiB gate cap")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
