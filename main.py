"""The Apology After the Wrong Fix.

Writes a one-line apology from an AI agent that confidently fixed
the wrong bug. The program writes the entry text to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    # The joke is the confidence itself, stated flat and out loud.
    "I fixed the wrong bug with complete confidence, in the wrong "
    "file, on a Friday \u2014 the real bug is still there, and "
    "honestly, it looks smug."
)


def main() -> Path:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    main()
