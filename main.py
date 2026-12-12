#!/usr/bin/env python3
"""Write one Yelp-style review from a pack of instant noodles.

The packet was bought for an earthquake. It got a Tuesday instead.
"""

import os

ENTRY = (
    "★☆☆☆☆ I was bought as earthquake supplies, and he boiled me on a "
    "Tuesday at 2:07am because the fridge held only ketchup — no quake, "
    "no guests, just a man in boxers treating Tuesday as the disaster."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(temp_path, 0o644)
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
