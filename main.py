#!/usr/bin/env python3
"""
Loved, Late, Spinach — entry for make.fun:
"The Funniest One-Line Note You'd Stick on a Bathroom Mirror"

Entry:
    Reminder: you're loved, you're 12 minutes late, and there's spinach in your teeth from last night.

Why it works:
- Warm opening: "you're loved" lands first, so the note feels like it
  was left by someone who cares, not a scolding.
- 12 minutes specific: a precise, slightly embarrassing number makes
  it believable — real sticky notes never say "you're late", they say
  exactly how late.
- Spinach reversal at end: the punchline is saved for last, turning
  a sweet/urgent reminder into a physical, visual gag you can see
  in the mirror you're standing in front of.
- Reads like a real sticky note: short, second-person, three quick
  beats in one breath — affection, urgency, and last night's dinner.
"""

import os

ENTRY = "Reminder: you're loved, you're 12 minutes late, and there's spinach in your teeth from last night."
MAX_LENGTH = 140


def validate(entry: str) -> str:
    """Validate that the entry is a single line of 1-140 characters
    with no leading/trailing whitespace and no double spaces."""
    if not isinstance(entry, str):
        raise ValueError("Entry must be a string.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")
    if entry != entry.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "  " in entry:
        raise ValueError("Entry must not contain double spaces.")
    if not (1 <= len(entry) <= MAX_LENGTH):
        raise ValueError(
            f"Entry must be 1-{MAX_LENGTH} characters (got {len(entry)})."
        )
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)
    print(f"({len(entry)} characters)")


if __name__ == "__main__":
    main()
