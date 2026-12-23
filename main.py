"""Emit the banned-already call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "BIP-54 would ban 64-byte Bitcoin; "
    "AI banned already."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Ban would, banned already.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
