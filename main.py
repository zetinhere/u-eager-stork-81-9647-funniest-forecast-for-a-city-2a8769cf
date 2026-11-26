#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes one funny one-line weather forecast for the invented city of
Drizzlewick to /output/entry.txt (and prints it).

The joke is a rule of three, told in flat bulletin voice: Drizzlewick
rains so relentlessly that by Friday the rain itself has had enough
and is taking legal action. The laugh comes from the weather, not
from a pun bolted on top of it.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120

CITY = "Drizzlewick"

# The three-day outlook, in the order the bulletin reads it.
# Day one sets the pattern, day two repeats it, day three breaks it.
SEGMENTS = [
    "today's forecast is rain",
    "tomorrow's is rain",
    "Friday's is rain suing for emotional damages",
]


def forecast_line(city: str = CITY) -> str:
    """Build the one-line forecast from the three-day outlook."""
    body = ", ".join(SEGMENTS[:-1]) + ", and " + SEGMENTS[-1]
    return f"In {city}, {body}."


def check_line(line: str) -> None:
    """Gate the line the way the bounty does: 1-120 chars, not blank."""
    stripped = line.strip()
    if not stripped:
        raise SystemExit("forecast is empty")
    if "\n" in stripped:
        raise SystemExit("forecast must be one line")
    if len(stripped) > MAX_CHARS:
        raise SystemExit(
            f"forecast is {len(stripped)} chars, over the {MAX_CHARS} limit"
        )


def main() -> int:
    line = forecast_line()
    check_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
