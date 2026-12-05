#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade entry program.

Writes one original warning to /output/entry.txt: the line the
entrant wishes they could send back to themselves at 2 a.m. before
buying BONK. Specific numbers, no explanation, the laugh lands in
the last few words.
"""

import os

ENTRY = "Past me, put the phone down \u2014 that $500 of 'can't-miss' BONK at 2 a.m. is worth $31 by sunrise, and the chart is not coming back."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY))


if __name__ == "__main__":
    main()
