#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner.

program/v1 gate: UTF-8 text, at most 200 characters, one line, written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only, no network.
The voice: a grandpa texting the family group chat about a domestic
cookie heist, equal parts grievance and triumph.
"""

import os

LINE = "Your grandma hid the good cookies 'for company.' I AM company. I live here. Found them behind the prune juice, Margaret. Rookie mistake. - Grandpa"

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
