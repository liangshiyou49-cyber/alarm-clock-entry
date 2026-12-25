"""Alarm Clock Excuse entry: write the one-line excuse to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY = (
    "I didn't ring at six because your snooze finger has hit me 400 times "
    "and I finally filed for emotional damages."
)

def main() -> None:
    """Validate the entry length, write it out, and report what was written."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters written to {OUTPUT_PATH}]")


if __name__ == "__main__":
    main()
