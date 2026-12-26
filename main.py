#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes one passive-aggressive note (at most 180 characters) of the
kind a mildly tired coworker tapes to a shared coffee machine after
finding two drops left in the pot, to /output/entry.txt for the
make.fun gate. The note acquits and convicts in one breath, which is
exactly the social move of leaving two drops behind: technically not
empty, spiritually a crime.
"""

import os

ENTRY = "Two drops left. Technically innocent, spiritually guilty."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(text):
    """Return the text if it passes the gate, else raise ValueError.

    The gate wants UTF-8 text of 1 to 180 characters, not only white
    space, a single line of family-friendly English. On top of that
    the note must carry no padding: every character the judge reads
    should be part of the sting.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry must not carry leading/trailing space")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be one line, no control characters")
    if "  " in text:
        raise ValueError("entry must not carry double spaces")
    if "two drops" not in text.lower():
        raise ValueError("entry must name the two drops it complains about")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", os.path.dirname(OUTPUT_PATH))
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read it back: what the gate reads must be exactly the entry.
    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("written entry differs from the validated text")
    print(f"wrote {len(text)} chars to {target}: {text}")


if __name__ == "__main__":
    main()
