# Daily Solana Research Formula

![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/ukyo9k/daily-solana-research-formula/rank.svg)
![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/ukyo9k/daily-solana-research-formula/reward.svg)

Entry for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f): a practical AI workflow formula that automates daily Solana market research and alerting — named data sources, an ordered daily loop, scored signals with real thresholds, routed alerts with dedupe and cooldowns, and a fail-safe that survives quiet Sundays and violent ones alike.

## How it works

Run `python3 main.py` and it writes the formula text to `/output/entry.txt` (597 characters, deterministic, Python 3 stdlib only).

The formula covers:

- **Ingest (07:00 UTC)** — CoinGecko API + Binance WS for SOL price, 24h volume and funding rate; Helius RPC for DEX volume, new pairs and whale transfers over $100k; LunarCrush + X API for sentiment.
- **Score** — 0–100 weighted score (momentum 30, volume spike 25, whale flow 25, sentiment 20); act only at ≥70 with a 24h move over 5% or whale inflow over $1M.
- **Alert** — Telegram bot with chart + source links, a daily digest at 18:00 UTC, dedupe by signal hash, a 6h cooldown per token, max 5 alerts/day.
- **Fail-safe** — rate-limit-aware, 3 retries with exponential backoff, cached last-good snapshot, page on-call if 2 feeds fail.
