#!/usr/bin/env python3
"""Emit the Session Expired entry line.

The entry rewrites the 'your session has expired, please log in
again' notice as one painful line: a concrete loss with a clock on
it, a second party who benefits, and the punch on the final words.

The seat-hold timer is the clock: the seats were held for ten
minutes, the session lasted nine, so the one-minute gap is the
whole injury. The daughter's graduation raises the stakes from a
lost reservation to a parent's one unrepeatable seat — the place
booked months ahead to watch their own child cross the stage,
understood by every reader without any couple context — and the
closing beat reverses the opening verb: the seats that were held
for you now hold strangers.
The theft is explicit and visible in one word, so the reader
finishes the picture alone. This program writes that single line
to /output/entry.txt exactly as stored in entry.txt beside it,
after checking the competition gate (1-199 characters, one
printable line) and the line's own invariants: the hold outlasts
the session, the occasion is named, the hold verb reverses onto
the strangers, and the punch word closes the line. Deterministic,
no network.
"""
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 199
SEAT_HOLD_MINUTES = 10
SESSION_MINUTES = 9
OCCASION = "graduation"
HOLD_VERB = "hold"
PUNCH_WORD = "strangers."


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
    if OCCASION not in line:
        raise SystemExit("the lost occasion must be named so the wince lands")
    if f"{HOLD_VERB} {PUNCH_WORD}" not in line:
        raise SystemExit("the hold must reverse: the seats now hold the strangers")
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
