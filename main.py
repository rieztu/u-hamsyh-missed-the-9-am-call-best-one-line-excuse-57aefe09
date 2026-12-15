#!/usr/bin/env python3
"""Emit the one-line excuse for missing the 9 a.m. call."""

import os


def excuse() -> str:
    ready_at = "8:52"
    woke_at = "9:31"
    return (
        f"Sorry I missed the 9 a.m. call — I was dressed and holding coffee "
        f"at {ready_at}, blinked with real commitment, and woke at {woke_at} "
        f"to find my eyelids had held the meeting without me."
    )


def destination() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main() -> None:
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(excuse() + "\n")


if __name__ == "__main__":
    main()
