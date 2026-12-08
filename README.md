# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/isyaweb-a11y/solana-formula-1208/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/isyaweb-a11y/solana-formula-1208/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the [make.fun bounty "The Daily Solana Research Formula"](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f) ($2, closes 9 Dec 2026 00:05 UTC).

`main.py` writes one practical AI workflow formula to `/output/entry.txt`: a
06:55 UTC daily loop that pulls SOL spot + perps (Binance, Coinbase), Helius
on-chain data, Birdeye and LunarCrush sentiment, scores each signal 0–3 in
Python against real thresholds (±3% vs 20d mean, volume 2× 30d avg, whale
inflow >$1M), alerts on Telegram only when the total is ≥6 and two independent
sources agree (one 07:00 digest, repeats muted 6h), and fails loudly — cached
calls, 429 backoff, 3 retries, pages on-call and posts "data stale" if any feed
is down more than 10 minutes.
