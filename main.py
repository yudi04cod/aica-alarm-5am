#!/usr/bin/env python3
"""Aica Alarm 5AM — deterministic make.fun entry (stdlib only)."""
import os

TEXT = "It's 5 a.m. I've watched you negotiate with mornings for years; today I'm not accepting 'five more minutes' as legal tender."
LIMIT = 140


def main():
    if not 1 <= len(TEXT) <= LIMIT or len(TEXT) != 124:
        raise ValueError(f"entry length {len(TEXT)} outside 1..{LIMIT} or not pinned at 124")
    if "\t" in TEXT or "  " in TEXT or "\n" in TEXT:
        raise ValueError("entry must be one clean line: no tabs, double spaces or newlines")
    if not TEXT.endswith("."):
        raise ValueError("entry must end with a period")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
