#!/usr/bin/env python3
# Second entry for the Your Session bounty, round 2.
# The judged deliverable is one line, written exactly as entered.
# No extra newline is added, so the file stays at 117 characters.
import os
from pathlib import Path

ENTRY_TEXT = "Your session has expired, please log in again. It held your work for 29 minutes, then dropped it at 30, on principle."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    # The grader reads /output/entry.txt as UTF-8, one line only.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    write_entry()
