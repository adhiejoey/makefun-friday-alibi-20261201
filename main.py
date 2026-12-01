"""Copy the Friday Afternoon Alibi entry to the grading output directory.

Reads entry.txt from the repo root, checks the house gate (1-160
characters, not only whitespace), and writes it byte-identical to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 160


def validate_entry(text):
    """Return an error string if text fails the house gate, else None."""
    if not text.strip():
        return "entry.txt is empty or only whitespace"
    if len(text) > MAX_ENTRY_LENGTH:
        return (f"entry is {len(text)} characters, over the "
                f"{MAX_ENTRY_LENGTH} gate")
    return None


def main():
    root = Path(__file__).resolve().parent
    text = (root / "entry.txt").read_text(encoding="utf-8")
    error = validate_entry(text)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
