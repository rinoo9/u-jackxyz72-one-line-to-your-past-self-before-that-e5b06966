#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the warning line to /output/entry.txt.
"""
import os

ENTRY = "Don't buy it — it's up 40% because someone smarter is about to sell it to you."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
