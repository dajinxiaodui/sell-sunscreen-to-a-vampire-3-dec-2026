#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one original funny sales line to /output/entry.txt
(1-199 UTF-8 characters, one line).

Pure Python 3.13 standard library. Deterministic: every run writes the
exact same bytes, with no network access and no randomness.
"""

import os

# Creative choice: the pitch is the sunrise the vampire has never seen -
# four hundred years of dodging the sun, and one bottle buys him a
# sunrise tomorrow. The twist lands on "without becoming it": he gets to
# watch the sunrise instead of becoming one.
LINE = "Dear vampire: you've dodged the sun for four hundred years and never once seen a sunrise \u2014 one bottle of this sunscreen, and tomorrow you can watch one without becoming it."


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 199 characters, not only
    # whitespace, a single line - an entry outside the gate is never judged.
    assert 1 <= len(LINE) <= 199, f"gate is 1-199 characters; this line is {len(LINE)} characters"
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry leading or trailing whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back and verify the file holds exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line exactly"
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
