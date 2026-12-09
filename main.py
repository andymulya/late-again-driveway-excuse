"""Staring at the Locked Door — one line for make.fun bounty u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.

Standard library only. Fully deterministic: the same bytes on every run.
Plausible, specific and self-incriminating; no stock traffic/alarm line.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — I left early, then spent twenty minutes in the driveway deciding if I'd locked a door I was staring at."
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
