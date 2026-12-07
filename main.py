#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Deterministic, stdlib only: no network, no randomness, no environment
input. Writes the single 106-character entry line plus a trailing
newline, and sets only the output file's mode to 0644.
"""

import os

LINE = "LGTM — I only read the diff summary, and the migration just renamed all 12,000 paying customers to 'test'."
OUTPUT = "/output/entry.txt"


def write_entry(path):
    """Write the entry line plus a trailing newline, then set mode 0644.

    Only the output file's mode is touched; the output directory itself
    is never chmodded.
    """
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    os.umask(0o022)
    write_entry(OUTPUT)


if __name__ == "__main__":
    main()
