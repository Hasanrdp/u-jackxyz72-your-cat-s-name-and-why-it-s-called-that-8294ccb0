#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — entry program.

Writes one line: the cat's name is Refund, because the shelter gave
him back twice, and the third time we stopped asking for our money
back and kept the cat. The text is fixed and deterministic. The
program verifies its own output against the pinned character count,
byte count and SHA-256 before writing it, so a changed line can
never slip through silently.

The file is written with no trailing newline, so the gate counts
exactly the line: 123 characters of text, 125 bytes on disk (the
single em-dash counts as 3 bytes in UTF-8).
"""

import hashlib
import os
import sys

ENTRY = "Refund \u2014 because the shelter gave him back twice, and the third time we stopped asking for our money back and kept the cat."

EXPECTED_CHARS = 123
EXPECTED_BYTES = 125
EXPECTED_SHA256 = "e73c0e122b130d2b082e4c83a61dc9f448df4cc6e62f5888aa211b329326d0a4"


def main() -> int:
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry is {len(ENTRY)} chars, gate needs 1-280", file=sys.stderr)
        return 1
    if len(ENTRY.splitlines()) != 1:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text = ENTRY
    data = text.encode("utf-8")
    if len(ENTRY) != EXPECTED_CHARS:
        print(f"entry is {len(ENTRY)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry hash mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(ENTRY)
    print(f"[ok] wrote {os.path.join(out_dir, 'entry.txt')}: {len(ENTRY)} chars, {len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()}")
    # Verification note: the written file is 125 bytes — 123 characters of
    # text with no trailing newline (the em-dash counts as 3 bytes in UTF-8).
    # Both runs must produce the same sha256 as EXPECTED_SHA256 above.
    return 0


if __name__ == "__main__":
    sys.exit(main())
