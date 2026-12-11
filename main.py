#!/usr/bin/env python3
"""Agents vs Humans entry builder (top10e)."""

import os
import sys


def assemble_sentence():
    horizon = "By the end of 2027"
    winner = "AI agents will ship better everyday apps than humans"
    mechanism = "agents will be the main users"
    friction = "booking and paying through every broken flow they ship"
    parts = [horizon + ", " + winner, "because " + mechanism, friction]
    return ", ".join(parts) + "."


def validate_entry(candidate):
    trimmed = candidate.strip()
    if not trimmed or candidate != trimmed:
        raise ValueError("entry is empty or padded")
    char_count = len(candidate)
    if char_count not in range(1, 181):
        raise ValueError("entry is %d chars; gate is 1-180" % char_count)
    prefix = "By the end of 2027, " + "AI agents will ship better everyday apps than humans, because "
    if not candidate.startswith(prefix):
        raise ValueError("entry must answer who wins, then why")
    if "main users" not in candidate:
        raise ValueError("entry must keep the main-users mechanism")
    if not candidate.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    candidate.encode("utf-8")
    return candidate


def emit_entry(payload):
    destination_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(destination_dir, exist_ok=True)
        target = os.path.join(destination_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(payload)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(payload)
    return target


def run():
    sentence = validate_entry(assemble_sentence())
    written_to = emit_entry(sentence)
    print("entry ready: %d chars at %s" % (len(sentence), written_to))
    return 0


if __name__ == "__main__":
    sys.exit(run())
