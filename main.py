# SPDX-License-Identifier: MIT
"""Write one funny excuse for forgetting a birthday."""

import os
from pathlib import Path

EXCUSE = (
    "I didn't forget your birthday \u2014 I remembered it last Tuesday so "
    "confidently that my brain filed it under 'already celebrated' and "
    "clocked out early."
)


def validate(excuse: str) -> None:
    """Enforce the brief: exactly one non-empty line, at most 200 chars."""
    if not excuse or excuse != excuse.strip():
        raise ValueError("excuse must be non-empty without outer whitespace")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")
    if len(excuse) > 200:
        raise ValueError(f"excuse is {len(excuse)} characters; limit is 200")


def main() -> None:
    validate(EXCUSE)
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != EXCUSE + "\n" or written.splitlines() != [EXCUSE]:
        raise RuntimeError("read-back mismatch: entry.txt is not the one line")
    print(EXCUSE)


if __name__ == "__main__":
    main()
