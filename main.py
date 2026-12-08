import os

ENTRY = (
    "Cron 06:55 UTC (Python+SQLite). 1) Birdeye/CoinGecko: SOL vs 24h VWAP. "
    "2) Helius RPC: TPS, Jupiter/Raydium DEX volume vs 7d mean, new mints. "
    "3) LunarCrush: Galaxy Score delta. 4) Claude Sonnet writes 5-line brief. "
    "Flags: price ±3%, DEX vol >2x, mints >3σ, Galaxy Δ>10. Telegram alert only if 2 independent sources agree; "
    "6h cooldown per signal; singles go to Discord digest. Feed down: cached data, 3 retries w/ backoff, "
    "daily API budget; 2 failed runs = 'PIPELINE DOWN' page. Fri: grade week's alerts, retune thresholds."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
