#!/usr/bin/env python3
"""Write the guilty-cat entry image to the output directory.

The finished 1024x1024 PNG lives beside this script as ``entry.png``.
Running the program validates it (PNG signature, IHDR dimensions and
the 1 MiB gate) and atomically copies it to ``$OUTPUT_DIR/entry.png``
(falling back to ``$MAKEFUN_OUTPUT_DIR``, then ``/output``).
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> str | None:
    """Return an error message if *data* fails the entry gate."""
    if len(data) > MAX_BYTES:
        return f"entry.png is {len(data)} bytes, over the 1 MiB limit"
    if not data.startswith(PNG_SIGNATURE) or len(data) < 24:
        return "entry.png is not a PNG"
    if data[12:16] != b"IHDR":
        return "entry.png has no IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        return f"entry.png is {width}x{height}, expected 1024x1024"
    return None


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    try:
        data = source.read_bytes()
    except OSError as exc:
        print(f"cannot read {source}: {exc}", file=sys.stderr)
        return 1

    error = validate(data)
    if error:
        print(error, file=sys.stderr)
        return 1

    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    temporary = output_dir / ".entry.png.tmp"
    with temporary.open("wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(temporary, 0o644)
    os.replace(temporary, destination)
    os.chmod(destination, 0o644)
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
