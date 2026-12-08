#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC call for tomorrow to entry.txt.
Stdlib only. Output dir comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_TEXT = (
    "BTC closes Dec 8 at $47,200 as pre-FOMC buyers defend the $46,191 day low "
    "and the BlackRock\u2013Coinbase\u2013Fidelity quantum-resistant plan steadies "
    "sentiment, with the Dec 9 FOMC decision 94% priced for a 25bp hike. "
    "Invalid below $45,868, the Dec 7 low."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
