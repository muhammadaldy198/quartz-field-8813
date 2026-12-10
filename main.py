# SPDX-License-Identifier: MIT
"""Writes the one-sentence dev horror story to /output/entry.txt."""
import os

STORY = "Our disk died Sunday and on restore night I found the backup had been failing since February, every night, on the same error: No space left on device."
OUT = "/output/entry.txt"

def main():
    # ponytail: sandbox guarantees /output exists or is creatable; makedirs keeps local runs identical
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(STORY + "\n")

if __name__ == "__main__":
    main()
