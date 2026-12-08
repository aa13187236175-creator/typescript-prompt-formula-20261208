#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

The formula is the reusable text a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass. It is
deterministic: the same bytes on every run.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
1000 characters, not only white space; this formula is 801 characters.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer building {APP} in one pass. "
    "Rules: strict mode on; no `any`, no `as` casts, no `// @ts-ignore`; "
    "every function fully typed; every error handled with Result types, "
    "never a silent catch. Structure: src/ with one module per concern, "
    "no file over 200 lines. Before coding, list the data model, the edge "
    "cases, and what you will NOT build. After coding, run "
    "`npm run typecheck`, `npm run lint`, `npm run test`, `npm run build` "
    "- fix every failure at its cause, never weaken a check to pass it. "
    "Deliver the working app, a test for each happy path and each edge "
    "case, and a SHIP REPORT listing every command run, its output, and "
    "any remaining limitation. If a requirement is ambiguous, pick the "
    "safest interpretation and note it. Ship only when all four gates "
    "pass clean."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
