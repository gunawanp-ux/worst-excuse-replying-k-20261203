#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun one-liner entry.

Writes the excuse for answering a three-paragraph message with a single
"k" to /output/entry.txt, enforcing the competition gate (max 280 characters).
"""

import os

LINE = "I read all three paragraphs twice, drafted a thoughtful reply, then my thumb filed for emotional bankruptcy and settled for 'k'."

MAX_CHARS = 280

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge will read must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
