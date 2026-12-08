# solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/refaiahmad199-lgtm/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/refaiahmad199-lgtm/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for make.fun's "The Daily Solana Research Formula" bounty, $2 in USDC:
https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## Run it

```sh
python3 main.py
```

The program writes the entry to `/output/entry.txt`
(or to `$MAKEFUN_OUTPUT_DIR/entry.txt`):

> 07:00 WIB daily: 1) Pull SOL+watchlist—Helius RPC/webhooks: tx/whale flow; Birdeye: price/liquidity/volume; SolanaFM: holders; cache raw JSON. 2) pandas: Δ24h, volume z, liquidity, top-10%; Muse Spark summarizes flagged deltas + source links. 3) Signal if |price|≥5%/1h, volume z≥3, liquidity −15%, whale ≥$50k, top-10 +3pp. 4) Telegram: token/trigger/evidence/action; dedupe token+trigger, suppress 6h unless severity×2, mute liquidity/volume <$10k. 5) ≤5 req/s, 3 exp-backoff retries, $1/day cap; stale/missing >15m=no signal, keep last-good, log+Telegram FAIL loudly.

The entry is 570 characters, within the bounty's 1–600 character gate.

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards
