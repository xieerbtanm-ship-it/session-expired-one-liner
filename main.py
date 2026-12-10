#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
'Your Session Has Expired: The One-Line Version That Hurts'
to /output/entry.txt.

The entry is a single sentence; the bounty requires it to be
between 1 and 199 characters long, so the program validates the
length before writing anything.
"""

from pathlib import Path

ENTRY = (
    "Your session has expired, taking with it 47 minutes of work and "
    "leaving behind the cruelest cursor blink: a tiny metronome for regret."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 199


def validate(text: str) -> str | None:
    """Return an error message if `text` is out of range, else None."""
    if not text:
        return "entry is empty; it must be at least 1 character"
    if len(text) > MAX_LENGTH:
        return (
            f"entry is {len(text)} characters, over the "
            f"{MAX_LENGTH}-character limit"
        )
    return None


def write_entry() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(f"error: {error}")
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and confirm what landed on disk is exactly the entry.
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        print("error: verification failed; file contents differ from entry")
        return 1

    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(write_entry())
