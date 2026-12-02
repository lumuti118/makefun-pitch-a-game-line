"""make.fun entry: Pitch a Game in One Line.

Writes the one-line game pitch to entry.txt in OUTPUT_DIR.
"""

import os

ENTRY = """TALK IT OUT: the final boss booked therapy with you — talk the villain out of the final fight before the hero kicks the door in."""
# The pitch above is the final entry line: do not edit it. It must stay
# within the competition's 1-140 character gate (128 characters) and be
# written byte-identical, with no trailing newline, to entry.txt.


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
