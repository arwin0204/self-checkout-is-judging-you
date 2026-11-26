#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry.

Writes one funny line in the voice of a smug, judgmental self-checkout
machine to <output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable the grader sets (it is the /output
mount in the sandbox); locally it defaults to "out".

The line is a fixed, hand-written remark: deterministic by design, so both
grading runs produce byte-identical output.
"""

import os
import sys

# The remark: smug machine voice, petty about the basket (twelve yoghurts
# and nothing else), with a sting at the end. Kept well under 200 chars.
# The "bagging area" callback is the machine's own catchphrase, turned back
# on the shopper: the till judges the basket, then the buyer.
LINE = (
    "Twelve yoghurts, no spoon, no plan. Congratulations, you've "
    "meal-prepped disappointment \u2014 please place your self-respect "
    "in the bagging area."
)

MAX_CHARS = 200


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: empty line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: line is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
