#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula to entry.txt. The grader runs this
program with MAKEFUN_OUTPUT_DIR set to the output mount (or /output by
default); the text is written with no trailing newline so the gate
counts exactly the formula's characters.
"""

import os

PROMPT_FORMULA = (
    "You are a senior TypeScript engineer. Build <APP> in <STACK> from "
    "<SPEC>: 1) Scaffold with strict tsconfig (strict, "
    "noUncheckedIndexedAccess, exactOptionalPropertyTypes); no `any`, no "
    "`as` casts, no `// @ts-ignore`, no `eslint-disable` -- type every "
    "boundary with zod schemas. 2) Structure src/{routes,services,lib}, "
    "one responsibility per file, pure functions where possible; every "
    "async call in try/catch returning Result<T,E>, never throw across "
    "boundaries; log all errors with context. 3) Tests: vitest unit "
    "tests for every service (happy, edge, failure) plus one Playwright "
    "smoke test per route; coverage >=80%. 4) Verify before shipping: "
    "run `npm run build`, `npm run lint`, `npm run test`, "
    "`npm run typecheck` -- all must pass with zero warnings; fix, never "
    "suppress. 5) Prove it: paste the full terminal output of all four "
    "commands plus a 5-line summary of files changed and risks. If any "
    "command fails, fix the cause and re-run the whole gate; do not claim "
    "done until green."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PROMPT_FORMULA)


if __name__ == "__main__":
    main()
