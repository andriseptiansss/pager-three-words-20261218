#!/usr/bin/env python3
"""Three-word production outage alert: writes one line to /output/entry.txt."""

import os
from pathlib import Path

ALERT = "Everyone Is Admin (Dave clicked the blue button twice)"
OUTPUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    # Gate + form: one line, 1-140 chars, exactly three words before the
    # parenthetical reason.
    head = ALERT.split("(", 1)[0].split()
    assert len(head) == 3, head
    assert 1 <= len(ALERT) <= 140, len(ALERT)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ALERT + "\n", encoding="utf-8")
    print(ALERT)


if __name__ == "__main__":
    main()
