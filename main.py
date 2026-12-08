#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

A small program that writes tomorrow's BTC call to /output/entry.txt.

The call (researched 2026-12-08, ~08:00 UTC, sources: CoinGecko/Binance
via Bybit, CoinGlass via Crypto Times, Farside Investors, CoinEdition):
  - BTC ~$47,800, up ~3.4% in 24h.
  - Saturday 2026-12-05 capitulation low: $40,875 (-25% from Tuesday's
    close, -66% from the $126,080 Oct 2025 record).
  - The washout flushed ~$3.9B of leveraged longs in 24h ($3.26B of it
    longs); 530k traders liquidated. US spot BTC ETFs bled $715.6M on
    Dec 3 and $535.7M on Dec 4, but the selling climaxed into the low.
  - Rebound shape: Dec 6 +7.78% (low $42,939 -> close $46,429),
    Dec 7 +2.40% (low $45,849 -> close ~$47,540). Two straight green
    days off a capitulation low, with Monday's low $45,849 held = dip
    buyers in control, shorts now crowded under the $50,000 level BTC
    lost on Friday. 24h volume $46-48B confirms the bounce is real
    money, not a thin-air drift.
  - $50,000 is the round number and the bullish trigger; $45,000 is
    the bearish trigger (CoinEdition). Dec 7 low $45,849 sits just
    above it, so a daily close below $45,000 is a clean, checkable
    invalidation.

Thesis: the washout is done, the bounce has follow-through, and the
next 24h squeezes shorts toward the $50,000 magnet. Invalidation is
a daily close below $45,000.
"""

import os

CALL = (
    "BTC reclaims $50,000 tomorrow: Saturday's $40,875 capitulation low "
    "flushed $3.9B of longs, dip buyers held $45,849 on Monday and printed "
    "two straight green days (+7.8%, +2.4%), so the washout flips into a "
    "short squeeze into the $50,000 level ETF sellers lost Friday. "
    "Dead on a daily close below $45,000."
)


def main() -> None:
    text = CALL.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 400 characters.
    assert 1 <= len(text) <= 400, f"call is {len(text)} chars, must be 1-400"
    assert text.count(".") >= 2, "call must be one or two sentences"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)}-char call to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
