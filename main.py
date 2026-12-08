import os

# Daily Solana research formula for make.fun (570 characters, limit 600).
# Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt, mode 0644.
ENTRY = (
    "07:00 WIB daily: 1) Pull SOL+watchlist—Helius RPC/webhooks: tx/whale flow; "
    "Birdeye: price/liquidity/volume; SolanaFM: holders; cache raw JSON. "
    "2) pandas: Δ24h, volume z, liquidity, top-10%; Muse Spark summarizes "
    "flagged deltas + source links. 3) Signal if |price|≥5%/1h, volume z≥3, "
    "liquidity −15%, whale ≥$50k, top-10 +3pp. 4) Telegram: "
    "token/trigger/evidence/action; dedupe token+trigger, suppress 6h unless "
    "severity×2, mute liquidity/volume <$10k. 5) ≤5 req/s, 3 exp-backoff "
    "retries, $1/day cap; stale/missing >15m=no signal, keep last-good, "
    "log+Telegram FAIL loudly."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
