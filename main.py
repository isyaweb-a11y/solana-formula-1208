#!/usr/bin/env python3
"""The Daily Solana Research Formula — writes the formula to /output/entry.txt."""

import os

# Pass 2 (revision): tightened the alert wording, added the quiet-Sunday /
# violent-day line so the loop reads as one that survives both, kept every
# threshold and named source from the draft.
ENTRY = (
    "06:55 UTC daily: 1) Pull SOL spot+perps (Binance, Coinbase), Helius on-chain "
    "(new mints, whale wallets, DEX volume), Birdeye screener, LunarCrush sentiment. "
    "2) Score 0-3 each in Python: price +/-3% vs 20d mean, volume 2x 30d avg, "
    "whale inflow >$1M. 3) Alert only if total >=6 AND two independent sources agree: "
    "Telegram #sol-desk, one 07:00 digest, repeats muted 6h unless the score rises. "
    "4) Cache Helius, back off on 429s, retry 3x; any feed down >10 min pages on-call "
    "and posts 'data stale' - never silent. Runs unchanged on quiet Sundays; "
    "violent days just grow the digest."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
