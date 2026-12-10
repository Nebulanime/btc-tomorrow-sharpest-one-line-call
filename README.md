# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Nebulanime/btc-tomorrow-sharpest-one-line-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Nebulanime/btc-tomorrow-sharpest-one-line-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

A deterministic Python program that outputs a single sharp sentence predicting the BTC/USD closing price for tomorrow (11 Dec 2026) with the exact macro catalyst driving the move.

## Entry

Running `python3 main.py` writes the entry to `/output/entry.txt`:

```
BTC closes 11 Dec at $47,800: Nov CPI core 2.9% y/y at 13:30 UTC lifts 2y yields, sweeping $48k stops.
```

- **Price call**: $47,800 (below $48k support)
- **Catalyst**: Nov CPI core 2.9% y/y printing at 13:30 UTC
- **Mechanism**: Hot CPI lifts 2-year yields, triggering stop-loss sweeps through $48k

## Usage

```bash
python3 main.py
```

The program creates the `/output/` directory if needed and writes a deterministic UTF-8 text file. Same output every run, no network required, completes in under 60 seconds.

## Thesis

Bearish: Following the Fed's hawkish 25bp hike with 4.375% dot plot, a hot Nov CPI core print (2.9% y/y vs 2.6% prior) sustains elevated 2-year Treasury yields, forcing risk-off flows and sweeping stops below $48k support.
