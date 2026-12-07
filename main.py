#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the reason an AI
agent gives for opening 47 browser tabs to fix a single typo. Each
answer opened three more tabs, and by tab 40 the typo had its own
Wikipedia page — a machine reasoning its way into absurdity, one
escalation further.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo because each answer opened "
    "three more, and by tab 40 the typo had its own Wikipedia page."
)

# The competition gates entry.txt at 1-200 characters (line + newline).
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
