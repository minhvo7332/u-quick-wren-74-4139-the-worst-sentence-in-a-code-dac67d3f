#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Deterministic, stdlib only: no network, no randomness, no environment
input. Writes the single 106-character entry line plus a trailing
newline, and sets only the output file's mode to 0644.
"""

import os

LINE = "LGTM \u2014 I only read the diff summary, and the migration just renamed all 12,000 paying customers to 'test'."


def main():
    os.umask(0o022)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
