#!/usr/bin/env python3
"""Session Expired one-liner entry (ungguli-5: D04 IVF-perished).

Writes the entry line to /output/entry.txt.
"""
from pathlib import Path

ENTRY = "For ten years they kept their last embryo frozen; she signed renew, his consent session expired before his name landed, and the clinic recorded: perished."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
print(ENTRY)
