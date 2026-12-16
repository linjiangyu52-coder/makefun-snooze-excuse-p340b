"""Entry for make.fun: The Funniest One-Line Excuse for Hitting Snooze.

Writes exactly one line (at most 120 characters) to /output/entry.txt.
The OUTPUT_PATH environment variable can override the destination,
which is handy for local testing.
"""

import os
from pathlib import Path

# Three alarms, nine minutes apart: snoozing is not laziness here,
# it is simply following the schedule I made for myself.
EXCUSE = (
    "I hit snooze because I set alarms for 7:00, 7:09, and 7:18, "
    "and I respect my schedule too much to skip steps."
)

MAX_LENGTH = 120


def validate(text: str) -> str:
    """Return the excuse unchanged if it obeys the one-line rules."""
    if not text or not text.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"excuse is {len(text)} characters; limit is {MAX_LENGTH}"
        )
    return text


def main() -> None:
    excuse = validate(EXCUSE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
