#!/usr/bin/env python3
"""A dog's one-line Yelp review of the vacuum.

Writes a single Yelp-style review, stars and all, to /output/entry.txt.
The vacuum is judged the way a dog judges a houseguest: it arrives
without ringing the doorbell, screams for an hour, eats the crumbs,
and smells like nothing at all.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The vacuum arrives unannounced, screams for an hour, "
    "eats my crumbs, and smells like nothing. One star. "
    "It never rang the doorbell."
)


def main() -> None:
    # The sealed gate wants 1 to 200 characters of UTF-8 text, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    assert 1 <= len(REVIEW) <= 200, f"review is {len(REVIEW)} chars"
    assert REVIEW.strip(), "review must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
