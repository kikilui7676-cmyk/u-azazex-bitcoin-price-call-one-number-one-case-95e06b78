#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes the forecast entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
Target hour: 21:00 WIB (14:00 UTC), 5 December 2026.
"""

import os

ENTRY = (
    "BTC $50,600 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "Down 9.7% in 24h and still sliding ($51,792 to $51,448 in minutes) "
    "after a 16% fall from $61,701; the $51,289 low breaks and the slide "
    "stalls just above $50,000, at $50,600. "
    "Wrong if $51,289 holds and $52,500 is reclaimed."
)


def main() -> None:
    # Gate check, mirroring the competition gate: UTF-8 text, 1-280 chars,
    # not only whitespace, one definite price (no range, no hedge).
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text == ENTRY, "entry must not start/end with whitespace"
    assert ENTRY.count("$50,600") == 2, "exactly one price call, stated twice"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write round-trips byte-identical before exiting.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == ENTRY, "entry.txt does not match ENTRY"
    print(f"wrote {path} ({len(ENTRY)} chars, {len(raw)} bytes)")


if __name__ == "__main__":
    main()
