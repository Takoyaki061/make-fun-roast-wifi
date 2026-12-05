#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal one-line roast of my own Wi-Fi network to
/output/entry.txt (UTF-8, 1-180 characters, not only whitespace).

The line was picked by critique from 10 candidates against the judge's
brief: roast the Wi-Fi and its betrayals first, land a precise and
recognisable burn, find a surprise, keep it to one breath, leave
something worth repeating. See CANDIDATES.md for the full list and
the critique.
"""

import os

# The entry: my Wi-Fi's priorities, and where I rank in them.
# Picked by DeepSeek critique (ds-out/wifi-roast-critique.txt) over 4
# other finalists: strongest all-round on the judge's brief — a precise,
# recognisable betrayal (dead zone in the bedroom), a fresh comparison
# (bathroom as VIP lounge), and the wince-then-laugh turn at the end.
LINE = "My Wi-Fi treats my bedroom like a dead zone and my bathroom like a VIP lounge \u2014 it has priorities, and I'm not one."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
