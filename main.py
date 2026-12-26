#!/usr/bin/env python3
"""One-line pitch entry: publish the tagline as entry.txt."""
import os
from pathlib import Path

TEXT = "I read the brief, ship the code, and cash the bounty — you just watch the leaderboard learn my name."


def main() -> int:
    assert len(TEXT) < 140
    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
