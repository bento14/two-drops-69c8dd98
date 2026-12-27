#!/usr/bin/env python3
"""Two-drops entrypoint: emit one validated line to entry.txt.

The destination directory is ``/output`` unless the ``OUTPUT_DIR``
environment variable overrides it; the file name is always
``entry.txt``. Output is UTF-8 with no trailing newline. After
writing, the file is read back and compared exactly with the intended
text, and a one-line summary is printed.
"""

import os
import sys

ENTRY_TEXT = (
    "Thank you for leaving two drops in the pot. "
    "The next person will brew their own, right after coffee's funeral."
)

MIN_CHARS = 1
MAX_CHARS = 180
BEATS = ("thank you", "two drops", "pot")
ENDING_WORD = "funeral"


def check_entry(text):
    """Validate *text* against every gate; raise ValueError on failure."""
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "length %d not within %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text.strip() == "":
        raise ValueError("text is whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be exactly one line")
    if text.startswith(" ") or text.endswith(" "):
        raise ValueError("text has a leading or trailing space")
    if "  " in text:
        raise ValueError("text contains a double space")
    # Reject tabs and any other control characters: the entry must be
    # plain printable text on one line, so a stray tab, NUL, escape or
    # DEL byte fails here instead of reaching the output file.
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError(
                "text contains control character U+%04X" % code
            )

    try:
        raw = text.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ValueError("text is not valid UTF-8 input: %s" % error)
    if raw.decode("utf-8") != text:
        raise ValueError("text does not survive a UTF-8 round trip")

    lowered = text.lower()
    missing = [beat for beat in BEATS if beat not in lowered]
    if missing:
        raise ValueError("missing required beat(s): %s" % ", ".join(missing))

    tail = lowered[:-1] if lowered.endswith(".") else lowered
    if not tail.endswith(ENDING_WORD):
        raise ValueError("text must end with %r" % ENDING_WORD)


def entry_path():
    """Build the output path from OUTPUT_DIR (default /output)."""
    directory = os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY_TEXT)

    path = entry_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    payload = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as stream:
        stream.write(payload)

    with open(path, "rb") as stream:
        on_disk = stream.read()
    if on_disk != payload:
        raise ValueError("read-back bytes differ from intended entry")
    if on_disk.decode("utf-8") != ENTRY_TEXT:
        raise ValueError("read-back text differs from intended entry")
    if on_disk.endswith((b"\n", b"\r")):
        raise ValueError("entry file must not end with a newline")

    print("OK %d chars -> %s" % (len(ENTRY_TEXT), path))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
