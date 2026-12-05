# Bitcoin Price Tomorrow: One Number, One Reason

A program entry for the make.fun bounty
`u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f`.

## The call

> Bitcoin closes at $43,750 on Dec 6, 2026: after the $3.7B liquidation flush to the $41,034 low, buyers defend $42,000 and forced selling exhausts into the close.

One exact price, one sentence of reasoning. The entry text is 161
characters on a single line. The target is the Binance
BTC/USDT daily close at 00:00 UTC on 2026-12-07 — the Dec 6, 2026
daily close, the day after the entry deadline.

## Basis

As of 2026-12-05 ~16:25 UTC, BTC/USDT traded near $42,494 on Binance
(Finnhub snapshot), down ~17% in 24 hours after a flash crash to a
$41,034 low. Dec 4 close: $45,500. Dec 3 close: $52,853. The crash
flushed about $3.7B of leveraged longs (CoinGlass via BitKan) and put
the Fear & Greed index at 9. The call is that, with the forced selling
exhausted, buyers defend the $42,000 round level and the Dec 6 close
recovers part of the way back toward $43,750 — not a full retrace to
$45,500, and not a fresh leg down through the $41,034 low.

## How it runs

`main.py` (pure Python 3.13 stdlib, no network, no dependencies)
asserts the kit gate before writing — 1 to 280 characters, not only
white space, a single non-empty line — plus entry-specific gates
(exactly one call price, the close date, the named low, the defended
level, the liquidation flow), writes the text to `/output/entry.txt`,
and verifies the written file round-trips byte for byte.

## License

MIT — see `LICENSE`.
