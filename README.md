# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yuyan5319-crypto/makefun-u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/yuyan5319-crypto/makefun-u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

**The call: BTC reclaims $50,000 tomorrow. Dead on a daily close below $45,000.**

> BTC reclaims $50,000 tomorrow: Saturday's $40,875 capitulation low flushed $3.9B of longs, dip buyers held $45,849 on Monday and printed two straight green days (+7.8%, +2.4%), so the washout flips into a short squeeze into the $50,000 level ETF sellers lost Friday. Dead on a daily close below $45,000.

## The evidence (checked live, 2026-12-08 ~08:00 UTC)

| Fact | Number | Source |
| --- | --- | --- |
| BTC now | ~$47,800, +3.4% in 24h | CoinGecko / Binance |
| Saturday capitulation low (Dec 5) | $40,875 | CoinGecko / CoinEdition |
| 24h liquidations into the low | ~$3.9B, $3.26B of it longs; ~530k traders wiped | CoinGlass via Crypto Times |
| Spot ETF outflows | $715.6M Dec 3 + $535.7M Dec 4 | Farside Investors |
| Dec 6 rebound | +7.78% (low $42,939 → close $46,429) | Binance daily |
| Dec 7 follow-through | +2.40% (low $45,849 → close ~$47,540) | Binance daily |
| 24h volume | $46–48B | CoinGecko |
| Bullish trigger / bearish trigger | $50,000 / $45,000 | CoinEdition |

## The thesis

Saturday was a genuine capitulation: a $3.9B long liquidation cascade, ETF
outflows peaking, price down 25% in three days and 66% off the $126,080
October 2025 record. The washout flushed the weak longs — and then dip
buyers stepped in with two straight green days, holding Monday's $45,849
low. That is the shape of a V-bottom with follow-through, not a dead-cat
bounce: the selling climaxed *into* the low, and the rebound has real
volume behind it.

With shorts now crowded under $50,000 — the round number BTC lost on
Friday and the level every bear is defending — the next 24 hours is a
short squeeze into that magnet. The call commits to the direction, the
target, and the single catalyst (capitulation washout → squeeze). It is
dead, cleanly and checkably, on a daily close below $45,000, just under
Monday's $45,849 low.

## How it runs

`main.py` writes the call (303 characters, two sentences) to
`/output/entry.txt` and asserts the competition gate itself: 1–400
characters, one or two sentences, direction + catalyst + invalidation
all present.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the program; writes the call to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet claim