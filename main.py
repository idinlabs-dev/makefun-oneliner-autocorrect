#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry.

Writes one single-line autocorrect fail to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate (from the competition rules): the file must be UTF-8 text of
1 to 199 characters, not only whitespace, a single line, nothing else.
This program is fully deterministic: same line, same bytes, every run.
No network, no randomness, stdlib only.
"""

import os
import sys

# The line. One clear slip (milk -> Mike), a real-text feel, consequence lands.
LINE = (
    "I texted my wife 'pick up milk' \u2014 autocorrect sent "
    "'pick up Mike', and now a stranger named Mike is waiting outside "
    "our house."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate is 1-199"
    assert text.strip(), "entry must not be only whitespace"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Real summary log to stderr: what was written and the gate check.
    print(
        f"wrote {path}: {len(text)} chars, 1 line, "
        f"{len(text.encode('utf-8'))} bytes, gate 1-199 OK",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
