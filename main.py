#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence SOL/USD price call for tomorrow (11 Dec 2026)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output/entry.txt).

The call is grounded in the live tape as of 10 Dec 2026 ~05:40 WIB:
SOL ~$62.00-62.10, 9 Dec range $58.88-$63.27, +~3.8% in 24h,
-12% over 7 days, -26% over 30 days, 24h volume ~$3.6B.
Read: SOL bounced hard off the $58.88 low and is reclaiming ground,
but still deep in a monthly downtrend -- a short-covering /
mean-reversion bounce is the sharp trade. Target $64.20 is a modest
extension above the $63.27 high.
"""

import os
import sys

ENTRY = (
    "Tomorrow SOL closes at $64.20 as shorts cover into the bounce off "
    "the $58.88 low, pushing price through $63.27 resistance on rising "
    "spot volume."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 160:
        print(f"entry is {len(text)} chars, over the 160 limit", file=sys.stderr)
        return 1
    if "tomorrow" not in text.lower() or "$" not in text:
        print("entry must name the day and an exact price level", file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("entry must be one complete sentence", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    data.decode("utf-8")  # verify valid UTF-8 round-trip
    with open(path, "wb") as f:
        f.write(data)  # no trailing newline

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
