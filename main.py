"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call to /output/entry.txt: one exact
Bitcoin price in USD for the Binance BTC/USDT daily close at 00:00 UTC
on 7 December 2026, plus one sentence of concrete reasoning.

The program runs offline in a sandbox, so the call is set at build
time using the market data available at that point: Bitcoin dropped
from roughly $60,000 on 2 December to roughly $43,300 on 5 December,
losing the $50,000 and $45,000 levels along the way, with an intraday
low close to $41,000. The call below carries that decline through the
$42,000 level into the 7 December close.
"""

import os
import sys

# The call: one exact price, one sentence of reasoning.
ENTRY_TEXT = (
    "Bitcoin closes at $41,850 on 7 December. "
    "The slide from $60,000 has already broken $50,000 and $45,000, "
    "and thin weekend selling breaks $42,000 next."
)


def main() -> int:
    text = ENTRY_TEXT.strip()
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        print(f"entry must be 1-280 characters, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or not text:
        print("entry must not be only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} characters, {len(encoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
