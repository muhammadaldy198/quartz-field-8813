# SPDX-License-Identifier: MIT
"""Self-check for the dev horror story gate and semantics."""
import subprocess
import sys

EXPECTED = "Our disk died Sunday and on restore night I found the backup had been failing since February, every night, on the same error: No space left on device."


def test_gate_and_semantics():
    subprocess.run([sys.executable, "main.py"], check=True)
    text = open("/output/entry.txt", encoding="utf-8").read()
    story = text.rstrip("\n")
    assert text.endswith("\n") and text.count("\n") == 1, repr(text)
    assert story == EXPECTED, repr(story)
    assert 1 <= len(story) <= 200, len(story)
    assert len(story.encode("utf-8")) <= 200
    assert story.strip() == story and story.strip()
    assert story.count("\n") == 0
    # exactly one sentence: single terminal period, no earlier sentence terminator
    assert story.endswith(".") and story[:-1].count(".") == 0, story
    assert story.count("!") == 0 and story.count("?") == 0
    assert story.endswith("No space left on device."), story
    print(f"PASS gate chars={len(story)} bytes={len(story.encode())} one-sentence one-line")
    print(story)


if __name__ == "__main__":
    test_gate_and_semantics()
