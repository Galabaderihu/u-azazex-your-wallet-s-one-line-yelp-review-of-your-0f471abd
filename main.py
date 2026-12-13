#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner. The comedy is bookkeeping: the wallet
remembers the exact price, the exact hour, and the subscription that
has been quietly renewing since March, and it is still the one being
called empty at the end.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "One star for Gary: $89 at 2:14 a.m. for a 'smart' water bottle, "
    "$6.99 a month since March for a meditation app opened once, "
    "and somehow I'm the one called empty."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if not line.startswith("One star for Gary:"):
        raise ValueError("the review must open with the star rating and a name")
    if "$89 at 2:14 a.m." not in line or "$6.99 a month since March" not in line:
        raise ValueError("keep both hard numbers: the impulse buy and the subscription")
    if not line.endswith("I'm the one called empty."):
        raise ValueError("the sting must land last")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
