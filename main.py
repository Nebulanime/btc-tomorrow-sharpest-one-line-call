# BTC Tomorrow: The Sharpest One-Line Call
# Bearish thesis: Nov CPI core 2.9% y/y at 13:30 UTC lifts 2y yields, sweeping $48k stops
# Close price: $47,800 (below $48k support)

SENTENCE = "BTC closes 11 Dec at $47,800: Nov CPI core 2.9% y/y at 13:30 UTC lifts 2y yields, sweeping $48k stops."

import os

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
