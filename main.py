#!/usr/bin/env python3
"""Write the one-line system prompt entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Before saying done, run the test that covers your change and paste its "
    "final output; if you cannot run it, state exactly what remains unverified."
)
assert 0 < len(ENTRY) <= 200, "the gate accepts 1-200 UTF-8 characters"

OUT = Path("/output/entry.txt")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
