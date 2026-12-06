"""One line to your past self before that trade.

Writes one warning sentence to /output/entry.txt: the buyer is not
early, he is the exit liquidity, and the developer has already
upgraded his profile picture to a yacht.
"""

import os

TRADE_WARNING = (
    "Don't buy it — you're not early, you're the exit liquidity, "
    "and the dev just changed his profile picture to a yacht."
)


def main():
    if "\n" in TRADE_WARNING or "\r" in TRADE_WARNING:
        raise ValueError("entry must be a single line")
    if len(TRADE_WARNING) > 200:
        raise ValueError("entry is longer than 200 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(TRADE_WARNING)
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != TRADE_WARNING:
        raise ValueError("written entry does not match the warning line")
    print("wrote {} characters to {}".format(len(TRADE_WARNING), out_path))


if __name__ == "__main__":
    main()
