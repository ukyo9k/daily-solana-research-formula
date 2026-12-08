#!/usr/bin/env python3
"""Daily Solana Research Formula.

Writes the formula text to /output/entry.txt.
Deterministic: the same bytes on every run. Python 3 stdlib only.
"""

import os

FORMULA = (
    "07:00 UTC cron runs research.py. 1) Ingest: CoinGecko API + Binance WS for SOL price, "
    "24h volume, funding rate; Helius RPC for DEX volume, new pairs, whale transfers >$100k; "
    "LunarCrush + X API for sentiment. 2) Score 0-100: momentum 30, volume spike 25, whale flow 25, "
    "sentiment 20. Act only if score >=70 AND (24h move >5% OR whale inflow >$1M). "
    "3) Alert via Telegram bot @soldesk with chart + source links; digest 18:00 UTC; dedupe by signal hash, "
    "6h cooldown per token, max 5 alerts/day. 4) Rate-limit-aware, retry 3x exponential backoff, cache last good snapshot, "
    "page on-call if 2 feeds fail."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
