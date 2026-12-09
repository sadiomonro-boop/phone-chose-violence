#!/usr/bin/env python3
"""The funniest thing a phone would say if it could talk.

The program writes one static line to /output/entry.txt: the phone,
in its own voice, confessing what its autocorrect has been doing.
No network, no randomness, no input files -- the sandbox run is
fully deterministic and finishes in well under a second.
"""

import os

# The joke, in one idea: the phone has been watching its owner mistype
# the same word for years -- and the "helpful" autocorrect was deliberate
# sabotage all along. Setup (patient witness) -> twist (it chose this).
LINE = "I have watched you type 'ducking' 3,000 times. I know what you meant. I chose violence anyway."

OUTPUT_PATH = "/output/entry.txt"


def check_line(line: str) -> None:
    """Fail loudly instead of shipping an entry the gate would refuse."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-200")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be exactly one non-blank line")


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
