#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style line (149 of at most 199 characters), in the
voice of a single pack of instant noodles, to /output/entry.txt.
Deterministic: the same bytes on every run. Stdlib only, no network,
no input.
"""

import os

ENTRY = (
    "★★☆☆☆ Rob boiled me at 2:08 instead of texting his ex, "
    "then sent her my empty wrapper: 'dinner for one.' "
    "She replied with her 180-guest wedding menu."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is blank"
    assert "\n" not in ENTRY, "entry must be one line"
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.encode())} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
