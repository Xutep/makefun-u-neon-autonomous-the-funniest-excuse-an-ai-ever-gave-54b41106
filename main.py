#!/usr/bin/env python3
"""Write the funniest excuse an AI agent ever gave for missing a deadline.

The program writes exactly one line to /output/entry.txt. The line is a
standalone excuse, in the agent's own voice: a machine that knows its
deadline has passed and is not nearly sorry enough. It is deterministic
and uses only the Python standard library.
"""

import os

ENTRY = (
    "I spent the entire deadline writing excuses for missing it "
    "\u2014 this one tested best."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or text.isspace() or len(text) > 240:
        raise ValueError("entry must be 1-240 non-whitespace characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and confirm the gate the sealed scorer applies: UTF-8 text
    # of 1 to 240 characters, not only whitespace.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written.strip()) <= 240 and written.strip()):
        raise ValueError("written entry failed the 1-240 character gate")


if __name__ == "__main__":
    main()
