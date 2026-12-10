#!/usr/bin/env python3
"""Emit the Session Expired entry line.

The entry rewrites the 'your session has expired, please log in
again' notice as one painful line: a concrete loss with a clock on
it, a second party who benefits, and the punch on the final words.

The seat-hold timer is the clock: the seats were held for ten
minutes, the session lasted nine, so the one-minute gap is the
whole injury. The closing beat names whose seat it was — Mom's,
a relation every reader carries, parent or graduate alike — and
reverses the opening verb: the seat that was held for her now
holds a stranger, and the stranger is filming your wave, so the
one gesture meant for family is recorded by the person who took
its place. The theft is explicit and visible, so the reader
finishes the picture alone. This program writes that single line
to /output/entry.txt exactly as stored in entry.txt beside it,
after checking the competition gate (1-199 characters, one
printable line) and the line's own invariants: the hold outlasts
the session, the seat owner is named, the hold verb reverses onto
the stranger, the stranger is filming, and the punch word closes
the line. Deterministic, no network.
"""
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 199
SEAT_HOLD_MINUTES = 10
SESSION_MINUTES = 9
SEAT_OWNER = "Mom's seat"
HOLD_REVERSAL = "holds a stranger"
THEFT_ACTION = "filming"
PUNCH_WORD = "wave."


def entry_line() -> str:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    lines = [part.strip() for part in text.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line; found {len(lines)}")
    line = lines[0]
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit(f"entry is {len(line)} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise SystemExit("entry must be one printable line without control characters")
    if SEAT_HOLD_MINUTES <= SESSION_MINUTES:
        raise SystemExit("the injury needs the seat hold to outlast the session")
    if SEAT_OWNER not in line:
        raise SystemExit("the seat owner must be named so the wince lands")
    if HOLD_REVERSAL not in line:
        raise SystemExit("the hold must reverse: the seat now holds a stranger")
    if THEFT_ACTION not in line:
        raise SystemExit("the stranger must be filming so the theft is visible")
    if not line.endswith(PUNCH_WORD):
        raise SystemExit(f"the punch must close the line: expected it to end with {PUNCH_WORD!r}")
    return line


def main() -> None:
    line = entry_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(line)} chars)")


if __name__ == "__main__":
    main()
