#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes one line (1-120 chars): the funniest excuse for being late to work.
Deterministic, stdlib only, no network.
"""

import os

EXCUSE = "Sorry I'm late — a goose challenged me to a staring contest on the way here, and I refuse to lose to a goose."


def main() -> None:
    # Gate self-check: entry must be 1-120 UTF-8 chars and not only whitespace.
    assert 1 <= len(EXCUSE) <= 120, f"entry is {len(EXCUSE)} chars"
    assert EXCUSE.strip(), "entry is blank"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
