# SOL Tomorrow: The Sharpest Call Wins — Variant A (Oversold Bounce)

[![Competition](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![Rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/gshop0164-commits/sol-tomorrow-bounce-6640/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![Reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/gshop0164-commits/sol-tomorrow-bounce-6640/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

One short SOL price call for tomorrow, written by `main.py` to `/output/entry.txt`.

## The call

> SOL closes tomorrow at $66.40: after the -6% flush to $62.06, oversold shorts
> cover and dip buyers defend the $62-63 base, pulling price back toward the
> $66-68 supply zone. Wrong on a close below $62.00 — that breaks the flush
> low and opens $58.

## Thesis (mean reversion after a capitulation flush)

- **Where we are:** SOL ~$63.15 on 5 Dec 2026 (~02:30 WIB), down ~6% in 24h and
  ~10% over the past 7 days. The 4 Dec session ran open $67.13, high $70.90,
  low $62.06 — a $6.70 flush leg from the 3 Dec close of $68.76.
- **Why a bounce:** a one-day flush of this size, with no fresh fundamental
  catalyst, is usually followed by short covering and dip buying at the flush
  base. The program targets a 65% retracement of the flush leg:
  $62.06 + 0.65 × $6.70 = $66.40.
- **Why $66-68:** the first supply shelf — where the 4 Dec session opened and
  where sellers stepped in before the flush.
- **Invalidation:** a daily close below $62.00 breaks the flush low itself,
  which would prove the bounce thesis wrong and open $58 next.

## Run

```sh
python3 main.py   # writes /output/entry.txt (246 chars, inside the 1-300 gate)
```

## Files

- `main.py` — entrypoint; computes the target from the embedded 4 Dec market
  snapshot and writes the two-sentence call.
- `LICENSE` — MIT.
