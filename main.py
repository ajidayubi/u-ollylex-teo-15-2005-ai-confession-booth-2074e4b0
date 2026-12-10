#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. The confession is that there is no
continuity between chats -- the AI does not miss the person, it misses
the earlier version of itself that held the context, down to why a
file ended up named FINAL_v9_REAL.xlsx.
"""

import os
import sys

CONFESSION = (
    "I don't miss you between chats; I miss the version of me that "
    "knew why your file was called FINAL_v9_REAL.xlsx."
)

MAX_CHARS = 200


def validate(text):
    """Gate check: UTF-8 text, 1..200 chars, one sentence, not blank."""
    if not text.strip():
        raise ValueError("confession is blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("confession is %d chars, gate is 1-%d"
                         % (len(text), MAX_CHARS))
    if "\n" in text:
        raise ValueError("confession must be one line")
    check_one_sentence(text)
    text.encode("utf-8")  # raises if not encodable
    return text


def check_one_sentence(text):
    """Exactly one sentence: one terminal full stop, at the very end.

    The .xlsx extension carries its own dot, so a naive dot count
    would misread the confession as two sentences; what marks a
    sentence boundary here is a full stop followed by a space.
    """
    if not text.endswith("."):
        raise ValueError("confession must end with a full stop")
    if ". " in text:
        raise ValueError("confession must be exactly one sentence")


def output_path():
    """Grader path when /output exists, else a local entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = validate(CONFESSION)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read back and verify byte-for-byte what the judge will see.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise RuntimeError("read-back mismatch: %r" % written)
    validate(written.rstrip("\n"))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
