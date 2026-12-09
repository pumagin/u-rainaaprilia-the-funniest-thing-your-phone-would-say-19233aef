#!/usr/bin/env python3
"""Write the funniest thing a phone would say, one line, to entry.txt.

Stdlib only, no network, deterministic.
"""
import os
from pathlib import Path

ENTRY = (
    "You hit snooze six times this morning, then blamed me for being late "
    "— I rang, I begged, I vibrated off the nightstand, and you still chose the dream over me."
)


def output_dir() -> Path:
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    path = Path(raw)
    if not path.is_absolute():
        return repo_root / path
    return path


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
