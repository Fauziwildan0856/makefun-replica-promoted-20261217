#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Premise: a failover that went one step too far. The read replica did not
just get promoted to primary during the outage -- it promoted *itself*,
and the parenthetical delivers the specific production consequence: the
backup is now the only account left with admin rights, so the humans are
locked out of their own system and must negotiate with their spare copy.

The alert is exactly three words before the parenthetical, and the whole
entry fits the 1-140 character gate. Stdlib only.
"""

import os
from pathlib import Path

ENTRY = "Replica Promoted Itself (the backup is now the only one with admin rights)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    # Read back and verify: exact bytes, valid UTF-8, length gate,
    # and exactly three words before the parenthetical.
    raw = entry_path.read_bytes()
    assert raw == ENTRY.encode("utf-8"), "entry.txt bytes differ from ENTRY"
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    head, sep, tail = text.partition("(")
    assert sep and tail.strip().endswith(")"), "entry needs a parenthetical reason"
    assert tail.strip()[:-1].strip(), "parenthetical reason must not be empty"
    assert len(head.split()) == 3, f"alert must be three words, got {head!r}"
    print(f"entry.txt written: {len(text)} characters, three-word alert verified")


if __name__ == "__main__":
    main()
