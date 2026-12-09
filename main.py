#!/usr/bin/env python3
"""The Brutally Honest One-Line Startup Pitch.

Writes a single brutally honest startup pitch (one sentence, <= 160
characters) to /output/entry.txt. Pure standard library, deterministic:
the same bytes on every run.
"""

import os

PITCH = (
    "Our SaaS charges startups $99 a seat to turn Slack chaos into a "
    "dashboard nobody opens, and our growth hack is selling it to the "
    "manager who caused the chaos."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 160, f"pitch is {len(text)} chars, must be 1-160"
    assert text.count(".") == 1, "pitch must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the round-trip: what the grader reads must be exactly the pitch.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        assert f.read() == text, "entry.txt round-trip mismatch"
    print(text)


if __name__ == "__main__":
    main()
