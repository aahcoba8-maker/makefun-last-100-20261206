"""What You'd Do With Your Last $100.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when the variable is unset).
Standard library only.
"""

import os

LINE = (
    "I'd buy a used $60 pressure washer, wash ten driveways at $25 each, "
    "and turn my last $100 into $40 of gas and $250 by Sunday \u2014 "
    "because a tool that pays you back beats cash sitting in a drawer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
