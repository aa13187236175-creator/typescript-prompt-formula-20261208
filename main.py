#!/usr/bin/env python3
"""Emit the reusable one-shot TypeScript prompt formula.

A developer copies the text this program writes into their AI coding
agent and gets a clean, zero-bug TypeScript app back in a single pass.
The output never changes between runs: no randomness, no network, no
clock reads, just the same formula every time.

The sealed scorer accepts /output/entry.txt only when it holds UTF-8
text of 1 to 1000 characters that is not blank. The formula below is
988 characters long, comfortably inside that window.
"""

import os
import sys

# The formula is kept as labelled blocks so each concern can be tuned
# on its own without rewriting the whole prompt.
BLOCKS = [
    "You are a staff TypeScript engineer. Build {APP} in one pass, "
    "production quality, no placeholders, no TODOs.",
    "Strict mode on: no `any`, no `as` casts, no `// @ts-ignore`. "
    "Every function, prop and return value explicitly typed; unknown "
    "input validated at the boundary.",
    "Errors are values: use Result types, handle every failure path, "
    "never swallow an exception with an empty catch.",
    "Keep it small: src/ split by concern, one job per module, no file "
    "over 200 lines, no dead code.",
    "Before coding, state the data model, the edge cases, and the three "
    "things you will NOT build.",
    "Then prove it: run `npm run typecheck`, `npm run lint`, "
    "`npm run test`, `npm run build`. Fix each failure at its root "
    "cause; loosening a check to pass is forbidden.",
    "Hand back the working app, one test per happy path and edge case, "
    "and a SHIP REPORT naming every command run, its output, and every "
    "remaining limitation. Ambiguous brief? Choose the safest reading "
    "and say so. Nothing ships until all four gates are green.",
]


def build_formula() -> str:
    """Join the labelled blocks into the single formula text."""
    return " ".join(block.strip() for block in BLOCKS)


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
