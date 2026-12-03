#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun one-liner entry.

Writes a single short Bitcoin price forecast (1-280 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falls back to ./output/entry.txt locally).
Standard library only; no network, no model calls, no file reads.
"""

import os

ENTRY = (
    "Bitcoin closes tomorrow at $91,500. Spot reclaimed $90,000 and held it "
    "two closes running, with ETF inflows positive a third session -- "
    "momentum points up, and $91,500 sits just above the $91,200 swing "
    "high. Wrong if the close falls back under $89,000; then $86,500 is next."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert "$91,500" in text, "entry must state a definite USD price"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
