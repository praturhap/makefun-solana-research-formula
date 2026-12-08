# The Daily Solana Research Formula

[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/praturhap/makefun-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/praturhap/makefun-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty
[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## What it does

`main.py` (pure Python standard library, no network, fully deterministic)
writes a practical AI workflow formula for automating daily Solana market
research and alerting to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`).

The formula runs on a 06:55 UTC cron: Birdeye/CoinGecko price vs 24h VWAP,
Helius RPC on-chain checks (TPS, Jupiter/Raydium DEX volume, new mints),
LunarCrush sentiment, and a Claude Sonnet 5-line brief — with real alert
thresholds, Telegram routing only when two independent sources agree, a 6h
per-signal cooldown, retry/backoff and a loud `PIPELINE DOWN` page on
repeated failure, plus a Friday self-grading loop that retunes thresholds.

## Run

```sh
python3 main.py
```

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt
```

Both runs produce byte-identical `entry.txt` (521 characters, UTF-8).
