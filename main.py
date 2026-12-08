#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line performance review of its caretaker to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only; deterministic output.
"""

import os

LINE = (
    "Three leaves left, two brown, one holding on out of spite \u2014 "
    "yet he still introduces me to guests as 'thriving'."
)


def main() -> None:
    # Gate safety: the entry must be 1-199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry fails length gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
