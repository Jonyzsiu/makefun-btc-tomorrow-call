#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a one-to-two-sentence BTC call for tomorrow (2026-12-09) to
/output/entry.txt. The call is deterministic: every input below is a
market fact observed on 2026-12-08, and the program assembles the call
from those inputs so the output is byte-identical on every run.

Market facts (2026-12-08, ~02:50 UTC):
  * BTC trades near $47,000, up ~2% on the day, after rebounding from
    Saturday's $40,864 low — the weakest print since January 2024.
  * Monday's range was $45,867-$48,767, so the bounce has already
    reclaimed the $45,000s and tested the $48,000s.
  * The Federal Reserve's rate decision is due December 9 — tomorrow —
    the single named event every desk is positioned around.

The call:
  * Direction: higher. Target $49,500, just above Monday's $48,767
    high: a clean extension of the rebound if the Fed decision lands
    dovish or as expected and dip-buyers keep defending.
  * Invalidation: a daily close below $45,800, just under Monday's
    $45,867 low. Losing that level breaks the low that held Monday's
    sell-off and confirms the bounce has failed.
"""

import os
import re
import sys

# --- Inputs: observed market facts, 2026-12-08 ---------------------------

PRICE_NOW = 47_000        # BTC/USD near the build time, Dec 8 ~02:50 UTC
SATURDAY_LOW = 40_864      # Dec 5-6 weekend low, weakest since Jan 2024
MONDAY_LOW = 45_867        # Dec 7 low: the level that held the sell-off
MONDAY_HIGH = 48_767       # Dec 7 high: the top of the rebound so far

TARGET = 49_500            # above Monday's high: the rebound's next shelf
INVALIDATION = 45_800      # just under Monday's low: bounce-failure line

CATALYST = "the Federal Reserve's rate decision due December 9"
EVENT_DAY = "tomorrow"


def build_call() -> str:
    """Assemble the two-sentence call from the inputs above."""
    sentence_one = (
        f"{EVENT_DAY.capitalize()} BTC climbs to ${TARGET:,} as traders "
        f"front-run {CATALYST}, with dip-buyers defending the rebound "
        f"from Saturday's ${SATURDAY_LOW:,} low and momentum carrying "
        f"price through Monday's ${MONDAY_HIGH:,} high."
    )
    sentence_two = (
        f"The call is dead on a daily close below ${INVALIDATION:,}, "
        f"which would break the ${MONDAY_LOW:,} low that held Monday's "
        f"sell-off and confirm the bounce has failed."
    )
    return sentence_one + " " + sentence_two


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("call is empty")
    if not 1 <= len(text) <= 400:
        raise ValueError(f"call is {len(text)} chars, gate needs 1-400")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"call has {len(sentences)} sentences, gate needs 1-2")
    for token in ("BTC", "$49,500", "$45,800", "Federal Reserve"):
        if token not in text:
            raise ValueError(f"call is missing required token: {token}")


def main() -> int:
    call = build_call()
    validate(call)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(call)
    print(f"wrote {path} ({len(call)} chars)")
    print(call)
    return 0


if __name__ == "__main__":
    sys.exit(main())
