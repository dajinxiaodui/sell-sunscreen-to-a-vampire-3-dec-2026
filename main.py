#!/usr/bin/env python3
"""Write one original funny line to the output file.

Pure Python 3.13 standard library. Deterministic: every run writes the
exact same bytes.
"""

import os

LINE = "Dear vampire: you've dodged the sun for four hundred years and never once seen a sunrise \u2014 one bottle of this sunscreen, and tomorrow you can watch one without becoming it."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
