"""Deliver the finished front page for Saturday 28 November 2026.

The picture is already drawn and stored in this repository as
``entry.png`` next to this file. This program does no drawing: it
reads those bytes and places an exact copy where the grader
collects it, ``$MAKEFUN_OUTPUT_DIR/entry.png`` (``/output`` when the
variable is unset), then reads the copy back and checks it matches,
so running it twice writes the same bytes both times.
"""

import os
import pathlib
import sys

IMAGE_NAME = "entry.png"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT = "/output"


def find_source() -> pathlib.Path:
    here = pathlib.Path(__file__).resolve().parent
    return here / IMAGE_NAME


def find_destination() -> pathlib.Path:
    target_dir = os.environ.get(OUTPUT_ENV, DEFAULT_OUTPUT)
    return pathlib.Path(target_dir) / IMAGE_NAME


def main() -> int:
    source = find_source()
    destination = find_destination()
    data = source.read_bytes()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    written = destination.read_bytes()
    if written != data:
        print("copy mismatch", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
