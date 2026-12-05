#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the warning line to /output/entry.txt.
"""
import os

ENTRY = "Don't buy it — it's up 40% because someone smarter is about to sell it to you."

# The sealed scorer accepts 1-280 chars of non-whitespace UTF-8; refuse
# loudly rather than writing an entry the judge would list as invalid.
assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry fails the 1-280 char rule"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
