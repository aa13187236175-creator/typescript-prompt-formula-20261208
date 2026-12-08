#!/usr/bin/env python3
"""Emit the one-shot TypeScript prompt formula, revised for reuse.

A developer pastes the text this program writes into their AI coding
agent and gets a clean, zero-bug TypeScript app back in a single pass.
The output is fixed: no randomness, no network, no clock reads, so
every run produces the same formula.

The sealed scorer accepts /output/entry.txt only when it holds UTF-8
text of 1 to 1000 characters that is not blank. The formula below is
kept inside that window and the program refuses to write it otherwise.
"""

import os
import sys

# The formula is built from labelled parts so each concern — role,
# typing, errors, scope, proof — can be tuned without touching the rest.
PARTS = [
    "You are a senior TypeScript engineer. Build {APP} in one pass: "
    "production quality, zero placeholders, zero TODOs, zero dead code.",
    "Strict mode everywhere: no `any`, no `as` casts, no `// @ts-ignore`, "
    "no `!` — every value typed at its boundary, every unknown input "
    "validated before it is used.",
    "Model errors as data with Result types; handle every failure path "
    "and never swallow an exception with an empty catch.",
    "Before coding, state the data model, the edge cases, and the three "
    "features you will NOT build.",
    "Then prove it: `npm run typecheck`, `npm run lint`, `npm run test`, "
    "`npm run build` must all pass. Fix each failure at its root cause, "
    "re-run the failing check to show it green, and never loosen a check "
    "to make it pass.",
    "Deliver the working app, one test per happy path and edge case, plus "
    "a SHIP REPORT listing every command run, its output, and every "
    "remaining limitation. Ambiguous brief? Pick the safest reading and "
    "say so. Nothing ships until all four gates are green.",
]


def build_formula() -> str:
    """Join the labelled parts into the single formula text."""
    return " ".join(part.strip() for part in PARTS)


def write_entry(text: str, out_dir: str) -> str:
    """Write text to entry.txt inside out_dir and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    formula = build_formula()
    if not 1 <= len(formula) <= 1000:
        print(f"formula is {len(formula)} chars, outside the 1-1000 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(formula, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
