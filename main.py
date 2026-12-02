#!/usr/bin/env python3
"""Rain Boot Kitten — Cutest Kitten Picture Showdown entry.

Reads the bundled ``kitten.png`` (a cream kitten sitting in a yellow
rain boot with a ladybug on its nose, 980x980 PNG) and writes it
verbatim to the output path the competition rules specify:

    $MAKEFUN_OUTPUT_DIR/entry.png   (when MAKEFUN_OUTPUT_DIR is set)
    /output/entry.png               (otherwise)

The picture is shipped as an asset and copied byte-for-byte; no image
library is used, so this program runs on the standard library alone.
"""

import os
import sys

ASSET_NAME = "kitten.png"
OUTPUT_NAME = "entry.png"

# PNG files begin with this exact 8-byte signature.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# Competition gate (RULES.txt): a whole PNG or JPEG, at most 1 MiB
# (1,048,576 bytes) and 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

# The asset is a 980x980 PNG of exactly 1,024,676 bytes.
EXPECTED_SIZE = 1_024_676
EXPECTED_WIDTH = 980
EXPECTED_HEIGHT = 980


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a PNG's IHDR chunk.

    Layout: 8-byte signature, then the IHDR chunk — 4-byte length,
    4-byte type "IHDR", then width and height as 4-byte big-endian
    integers. Raises ValueError on anything malformed.
    """
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def validate(data: bytes, source: str) -> str | None:
    """Return an error message if the asset fails a check, else None."""
    if not data.startswith(PNG_MAGIC):
        return f"{source} is not a PNG file"
    if len(data) > MAX_BYTES:
        return f"{source} is {len(data)} bytes, over the {MAX_BYTES} byte limit"
    try:
        width, height = png_dimensions(data)
    except ValueError:
        return f"{source} has a malformed PNG header"
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        return f"{source} is {width}x{height}, over the {MAX_DIMENSION}x{MAX_DIMENSION} limit"
    if len(data) != EXPECTED_SIZE:
        return f"{source} is {len(data)} bytes, expected {EXPECTED_SIZE}"
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return f"{source} is {width}x{height}, expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
    return None


def asset_path() -> str:
    """Path of the bundled kitten picture, next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def output_path() -> str:
    """Output path: $MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, OUTPUT_NAME)


def main() -> int:
    source = asset_path()
    dest = output_path()

    with open(source, "rb") as f:
        data = f.read()

    error = validate(data, source)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(dest), exist_ok=True)
    # Write the final file directly (never a temp file): the grader reads
    # the output as another user, so it must be world-readable.
    with open(dest, "wb") as f:
        f.write(data)
    os.chmod(dest, 0o644)

    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
