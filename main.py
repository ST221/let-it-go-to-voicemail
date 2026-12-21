"""Writes an excuse for sleeping through the alarm to entry.txt.

The sleeper did hear the alarm. They took it for a phone call, and they
never answer phone calls, so the excuse ends on a habit everyone shares.
"""

import os
from pathlib import Path

MAX_CHARS = 140

LINE = "I heard it, but I thought it was someone calling, so I let it go to voicemail like always."


def problems(line: str) -> list[str]:
    """Lists what is wrong with the line; empty means it may be entered."""
    found = []
    if not line.strip():
        found.append("the line is empty")
    if len(line) > MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if len(line.splitlines()) != 1:
        found.append("the line must be one line")
    return found


def main() -> None:
    found = problems(LINE)
    if found:
        raise SystemExit("line refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
