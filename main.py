#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

The backup plan in one sentence: teach the dog three new tricks, name
them after passwords, and panic when the banking one gets performed for
the neighbors. The gag is a three-beat escalation -- a wholesome dog
lesson, a careless naming choice, then a public security incident --
with the number three doing real work, because exactly one of the
tricks is the dangerous one and the sentence saves it for last.

This program writes that single sentence to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (falling back to
/output), after checking the competition gate locally: UTF-8 text of
1 to 240 characters, one line, one sentence, and no links, account
names, personal details or file references. The file is written with
mode 0644 and no trailing newline, so what the judge reads is exactly
the sentence and nothing else.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies, I will teach the dog three new tricks, "
    "name them after my passwords, and panic when he performs the "
    "banking one for the neighbors."
)

MIN_CHARS = 1
MAX_CHARS = 240
FORBIDDEN = ("http://", "https://", "www.", "@", ".txt", ".py", "/")


def validate(text):
    """Return a list of gate problems with the entry text."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    if not text.strip():
        problems.append("entry is only white space")
    if "\n" in text or "\r" in text:
        problems.append("entry is not one line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry is not exactly one sentence")
    if "!" in text or "?" in text:
        problems.append("entry has extra sentence terminators")
    lowered = text.lower()
    for token in FORBIDDEN:
        if token in lowered:
            problems.append(f"entry contains forbidden token {token!r}")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems


def output_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main():
    # The sentence is fixed at authoring time; validation is a guard
    # against an edit ever pushing it outside the gate unnoticed.
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
