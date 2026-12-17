"""Write one argument-ending group-chat reply to the entry file.

A mock-official ruling with a cost nobody wants to pay: the next
person to screenshot the argument hosts, cooks, and does dishes.
The chat goes quiet on its own.
"""

import os

RULING = "Ruling from the couch: whoever sends the next screenshot of this argument "
PENALTY = "is hosting, cooking, and doing dishes."
# 112 characters, 18 words: inside the 280 cap and 25-word limit.
LINE = RULING + PENALTY


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
