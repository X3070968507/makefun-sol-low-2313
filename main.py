"""Emit a single bold call on Solana's lowest price over the next day."""

import os

PREDICTION = (
    "$55.86 is where SOL bottoms in the next 24 hours: rallies keep "
    "stalling under $62, so sellers will sweep the recent lows once more."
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
