"""Emit a single bold call on Solana's lowest price over the next day."""

import os

PREDICTION = (
    "$55.41 will be SOL's 24-hour low: after failing to reclaim $62.23, "
    "sellers target the Dec 6 $56.49 shelf and force one liquidation wick through it."
)


def main() -> None:
    target = "/output"
    try:
        os.makedirs(target, exist_ok=True)
    except OSError:
        target = "output"
        os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
