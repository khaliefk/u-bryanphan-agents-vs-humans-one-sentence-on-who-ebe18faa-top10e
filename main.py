#!/usr/bin/env python3
"""Entry for Agents vs Humans: One Sentence on Who Wins (top10e resubmit candidate)."""

import os
import sys

ENTRY = "By the end of 2027, AI agents will ship better everyday apps than humans, because agents will be the main users, booking and paying through every broken flow they ship."


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry is %d chars; gate is 1-180" % len(text))
    if not text.startswith("By the end of 2027, AI agents will ship better everyday apps than humans, because "):
        raise ValueError("entry must answer who wins, then why")
    if "main users" not in text:
        raise ValueError("entry must keep the main-users mechanism")
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print("entry ready: %d chars at %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
