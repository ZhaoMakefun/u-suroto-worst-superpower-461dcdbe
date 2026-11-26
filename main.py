#!/usr/bin/env python3
"""Worst Superpower — a power that is technically useful and
practically useless.

The script checks the submission (one line, non-empty, no more
than 140 characters, UTF-8) and then writes it to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when that variable is absent.
"""

import os
import sys

SUBMISSION = "The power to instantly know the exact time in every time zone — but only while you are already late."
CEILING = 140


def complain(message):
    sys.stderr.write(f"bad entry: {message}\n")
    sys.exit(1)


cleaned = SUBMISSION.strip()
if not cleaned:
    complain("nothing left after stripping whitespace")
if len(cleaned) > CEILING:
    complain(f"{len(cleaned)} characters exceeds the {CEILING}-character ceiling")
if "\n" in cleaned or "\r" in cleaned:
    complain("the entry must be a single line, no line breaks")

data = cleaned.encode("utf-8")
folder = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "entry.txt"), "wb") as handle:
    handle.write(data)
