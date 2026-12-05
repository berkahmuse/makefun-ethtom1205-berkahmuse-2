"""ETH Tomorrow entry: conditional reclaim squeeze after a capitulation flush.

Levels are anchored to verified spot data recorded in STRATEGY.md:
spot 1282.8 USDT (2026-12-05 16:13:40 UTC, Finnhub/Binance ETH/USDT),
session low 1243.2, prior-day (Dec 4) close 1414.43.
"""
import os

SPOT = 1282.8
RECLAIM = 1300
TARGET = 1414
INVALIDATION = 1243


def build_entry() -> str:
    # Step 1: state the single call with concrete levels.
    call = (
        f"Call: from $1,283, ETH closes an hour above ${RECLAIM:,} "
        f"tomorrow and squeezes to ${TARGET:,}, the Dec 4 close."
    )
    # Step 2: causal mechanism - trapped late sellers, stops, thin liquidity.
    mechanism = (
        "After an 18% flush to $1,243, sellers who chased below the round "
        "$1,300 are trapped if price closes back above it; their stops and "
        "short covering, not fresh conviction, supply the first bid, and "
        "liquidity thins toward $1,414 where late shorts defend the prior "
        "close. That is a positioning squeeze, not a trend reversal."
    )
    # Step 3: precise, checkable invalidation.
    invalidation = (
        f"Invalidation: any 1-hour close below ${INVALIDATION:,}, today's "
        "low, proves the flush is still finding forced sellers and kills "
        "the squeeze."
    )
    entry = " ".join([call, mechanism, invalidation])
    assert 1 <= len(entry) <= 600, len(entry)
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)
    print(f"chars={len(entry)}")


if __name__ == "__main__":
    main()
