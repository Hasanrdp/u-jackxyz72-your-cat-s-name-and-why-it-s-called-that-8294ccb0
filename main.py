#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Entry for make.fun competition
u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

The program writes one line of plain text to /output/entry.txt: the cat's
name, and the real reason behind it. No network, no randomness, no clock:
every run writes the exact same bytes, pinned below by hash and length so
any change is caught before the file is written.
"""

import hashlib
import os
from pathlib import Path

LINE = (
    "Refund \u2014 because the shelter gave him back twice, and the third "
    "time we stopped asking for our money back and kept the cat."
)

# Pinned expected output: the exact bytes the program must write.
EXPECTED_BYTES = 125
EXPECTED_SHA256 = (
    "e73c0e122b130d2b082e4c83a61dc9f448df4cc6e62f5888aa211b329326d0a4"
)


def main() -> None:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"entry byte count changed: got {len(data)}, "
            f"expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"entry hash changed: got {digest}, expected {EXPECTED_SHA256}"
        )
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(
            f"entry character count out of gate range: {len(LINE)}"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(data)
    print(
        f"wrote {out_path} ({len(data)} bytes, "
        f"sha256 {digest}, {len(LINE)} characters)"
    )


if __name__ == "__main__":
    main()
