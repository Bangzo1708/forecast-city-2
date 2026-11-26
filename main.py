#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — round 2 entry.

Writes one line (<= 120 chars) to /output/entry.txt: the funniest weather
forecast for a city that does not exist.

Three candidates were drafted against the judge's brief, in order of
importance: (1) a forecast for an invented city, (2) funny on first read
with the laugh coming from the weather itself, (3) flat official bulletin
phrasing that then breaks, (4) a city name and detail that fit the absurd
weather, (5) no wasted word.

Candidates:

  A. "Tonight in Fogbottom: dense fog, visibility 0 metres - residents are
     asked to stop walking into each other." (107 chars)
     Solid: the fog itself causes the joke, and the bulletin tone is right.
     Weakness: two-part structure, the punchline is a polite request rather
     than weather, and "fog town" is a well-worn gag.

  B. "In Umbrella Falls, expect heavy rain all week, mostly umbrellas."
     (64 chars)
     The winner. The city name sets the trap, the flat bulletin phrase
     "expect heavy rain all week" walks straight into it, and the last two
     words spring it: the rain IS umbrellas. The laugh comes from the
     weather itself, not from a pun bolted on, it lands on the first read,
     and at 64 characters there is not one wasted word.

  C. "In Wobbleton, winds of 90 mph will rearrange the town slightly;
     residents are asked to note where their houses land." (116 chars)
     Funny image and a fitting city name, but it spends 116 characters on a
     joke that B lands in 64, and "houses landing elsewhere" is a second
     beat that dilutes the first.

Choice: B. Most on-brief, most original, most memorable at first glance.
"""

from __future__ import annotations

import hashlib
import os
import sys

# The three drafted candidates, in the order above.
CANDIDATES: tuple[str, ...] = (
    "Tonight in Fogbottom: dense fog, visibility 0 metres - residents are "
    "asked to stop walking into each other.",
    "In Umbrella Falls, expect heavy rain all week, mostly umbrellas.",
    "In Wobbleton, winds of 90 mph will rearrange the town slightly; "
    "residents are asked to note where their houses land.",
)

# Index of the chosen entry: B, "Umbrella Falls". See the module docstring
# for why it beat A and C.
CHOSEN_INDEX = 1

ENTRY = CANDIDATES[CHOSEN_INDEX]

# The gate: 1 to 120 characters, UTF-8, not only whitespace, one line.
MAX_CHARS = 120


def validate(text: str) -> None:
    """Fail loudly if the entry would not pass the sealed gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} cap"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    # Read the file back and confirm it is byte-identical to what we
    # intended: a half-written or newline-mangled file must fail here,
    # not silently reach the judge.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY:
        raise RuntimeError(f"{path} round-trip mismatch: {written!r}")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"entry ({len(ENTRY)} chars): {ENTRY}")
    print(f"sha256: {digest}")
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
