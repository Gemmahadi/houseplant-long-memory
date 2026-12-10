"""Houseplant's Long Memory — one-line entry writer.

Assembles the plant's note from its polite opening, the one concrete
detail that proves the long memory, and the cutting close, then writes
exactly that single line to /output/entry.txt (no trailing newline).
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200

_OPENING = "Thank you for watering me today"
_DETAIL = "I dropped my eleventh leaf this morning"
_CLOSE = "so the timing was perfect."


def build_note() -> str:
    return f"{_OPENING} \u2014 {_DETAIL}, {_CLOSE}"


def check_note(note: str) -> None:
    if not note.strip():
        raise ValueError("note is empty")
    if not MIN_CHARS <= len(note) <= MAX_CHARS:
        raise ValueError(f"note is {len(note)} characters, gate is {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in note:
        raise ValueError("note must stay a single line")


def main() -> None:
    note = build_note()
    check_note(note)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(note)


if __name__ == "__main__":
    main()
