#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Entry for make.fun bounty
`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`.

The program writes exactly one line to /output/entry.txt: a single predicted
lowest SOL price in USD for the next 24 hours, followed by a few words on why.

Market read (verified 9 Dec 2026 ~09:30 WIB, Finnhub / CoinGlass / Darvas):
  SOL ~$59.90 (+1.3% 24h, -15% 7d, -30% 30d)
  24h low $58.54 | 8 Dec low $58.68 | 7 Dec low $58.94
  6 Dec low $56.49 (capitulation wick, day range $56.49-$63.00)
  7-day low $53.95
  FOMC decision 10 Dec 02:00 WIB falls INSIDE the 24h window: a 25bp hike is
  ~95% priced in, so the swing factor is the 2027 dot plot + Warsh's tone.

The call: the hike lands hawkish enough to flush SOL through the Dec 6 low.
The flush retraces 90% of the distance from the Dec 6 low ($56.49) toward
the 7-day low ($53.95) -- a sweep of the Dec 6 low that stops just above
the 7-day low, where buyers stepped in before:

    56.49 - 0.9 * (56.49 - 53.95) = 54.204 -> $54.20

Deterministic: stdlib only, no network, no randomness, no clock. The same
input levels always produce the same line.
"""

import os

# Verified market levels, 9 Dec 2026 ~09:30 WIB (USD).
CURRENT_PRICE = 59.90   # SOL spot at research time
LOW_24H = 58.54         # lowest print of the last 24 hours
LOW_DEC_6 = 56.49       # 6 Dec capitulation-wick low
LOW_7D = 53.95          # 7-day low
# 0.9 (not 1.0): the flush nearly retests the 7-day low but stops just
# above it, where buyers stepped in before -- a sweep, not a breakdown.
SWEEP_FRACTION = 0.9    # flush retraces 90% of Dec-6-low -> 7-day-low

OUTPUT_PATH = "/output/entry.txt"


def lowest_price_call() -> float:
    """Sweep target: 90% of the way from the Dec 6 low toward the 7-day low."""
    call = LOW_DEC_6 - SWEEP_FRACTION * (LOW_DEC_6 - LOW_7D)
    return round(call, 2)


def entry_line() -> str:
    call = lowest_price_call()
    # Sanity: the call must sit below the Dec 6 low but above the 7-day low,
    # and below the current price -- otherwise the thesis is broken.
    assert LOW_7D < call < LOW_DEC_6 < CURRENT_PRICE, (
        f"call {call} outside (7d low {LOW_7D}, Dec 6 low {LOW_DEC_6})"
    )
    return f"${call:.2f} \u2014 FOMC-hike flush sweeps the ${LOW_DEC_6:.2f} Dec 6 low."


def main() -> None:
    line = entry_line()
    assert 1 <= len(line) <= 180, f"entry must be 1-180 chars, got {len(line)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
