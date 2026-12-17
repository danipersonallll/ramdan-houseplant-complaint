#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: emits the plant's text."""
import os

COMPLAINT = (
    "Day 7 without water. I have started telling the succulent your "
    "secrets, and she has seen things now. Water me and she forgets "
    "everything."
)


def leaf_note() -> None:
    assert len(COMPLAINT) <= 160  # gate: at most 160 characters
    greenhouse = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(greenhouse, exist_ok=True)
    leaf = os.path.join(greenhouse, "entry.txt")
    with open(leaf, "w", encoding="utf-8") as pot:
        pot.write(COMPLAINT + "\n")


if __name__ == "__main__":
    leaf_note()
