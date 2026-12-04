#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — variant A (oversold-bounce call).

Writes a single 1-2 sentence SOL price call for tomorrow to /output/entry.txt.

Market snapshot (5 Dec 2026, ~02:30 WIB, sources: CoinGlass / Bybit / Finnhub):
  - SOL ~$63.15, down ~6% in 24h and ~10% over the past 7 days.
  - 4 Dec session: open $67.13, high $70.90, low $62.06, close ~$63.15.
  - 3 Dec close: $68.76. The 4 Dec flush from $68.76 to $62.06 is a $6.70
    capitulation leg, the sharpest single-day drop of the week.

Model (mean reversion after a capitulation flush):
  - A one-day flush of this size, with no fresh fundamental catalyst, is
    usually followed by short covering and dip buying at the flush base.
  - Target = flush low + 0.65 * (prior close - flush low)
          = 62.06 + 0.65 * 6.70 = 66.42  ->  $66.40 (rounded to the dime).
  - The $66-68 zone is the first supply shelf: it is where the 4 Dec
    session opened and where sellers stepped in before the flush.
  - Invalidation: a daily close below $62.00 breaks the flush low itself,
    which would prove the bounce thesis wrong and open $58 next.
"""

import os

# --- market inputs (4 Dec 2026 session, USD) ---
PRIOR_CLOSE = 68.76      # 3 Dec close
FLUSH_LOW = 62.06        # 4 Dec intraday low
TODAY_CLOSE = 63.15      # 4 Dec close, ~02:30 WIB 5 Dec
DAY_CHANGE_PCT = -6.0    # 24h change, percent
WEEK_CHANGE_PCT = -10.0  # 7-day change, percent

RETRACE = 0.65           # share of the flush leg the bounce retraces
INVALIDATION = 62.00     # close below this breaks the flush low
NEXT_SUPPORT = 58.00     # next shelf if invalidation triggers


def build_call() -> str:
    flush_leg = PRIOR_CLOSE - FLUSH_LOW
    target = FLUSH_LOW + RETRACE * flush_leg
    target = round(target * 10) / 10  # to the dime: $66.40
    supply_low = int(target)
    supply_high = int(PRIOR_CLOSE)  # truncate, not round: keeps the $66-68 shelf tight

    sentence_1 = (
        f"SOL closes tomorrow at ${target:.2f}: after the "
        f"{DAY_CHANGE_PCT:.0f}% flush to ${FLUSH_LOW:.2f}, oversold shorts "
        f"cover and dip buyers defend the ${int(FLUSH_LOW)}-{int(TODAY_CLOSE)} "
        f"base, pulling price back toward the ${supply_low}-{supply_high} "
        "supply zone."
    )
    sentence_2 = (
        f"Wrong on a close below ${INVALIDATION:.2f} -- that breaks the "
        f"flush low and opens ${NEXT_SUPPORT:.0f}."
    )
    return sentence_1 + " " + sentence_2


def main() -> None:
    text = build_call()
    assert 1 <= len(text) <= 300, f"entry is {len(text)} chars, gate needs 1-300"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()
