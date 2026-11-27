#!/usr/bin/env python3
"""Hand in the front page: copy this repository's entry.png to the
output directory.

The output directory is the one named by the MAKEFUN_OUTPUT_DIR
environment variable when it is set, and /output otherwise. The copy
is a plain byte-for-byte transfer, so repeated runs deliver exactly
the same file.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def target_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out_dir = target_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as fh:
        payload = fh.read()
    with open(dest, "wb") as fh:
        fh.write(payload)
    print("delivered %d bytes to %s" % (len(payload), dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
