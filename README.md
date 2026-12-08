# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/gunawanp-ux/ts-prompt-formula-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/gunawanp-ux/ts-prompt-formula-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty **One-Shot TypeScript Prompt Formula** — a
reusable prompt formula a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in a single pass.

## The formula

It sets the agent's role (senior TypeScript engineer) and three
placeholders — `<APP>`, `<STACK>`, `<SPEC>` — so it adapts to any project.
Non-negotiable constraints: strict tsconfig, no `any`, no `as` casts, no
`@ts-ignore`, no `eslint-disable`, every boundary typed with zod schemas.
Structure rules (one responsibility per file, `Result<T, E>` error
handling, never throw across boundaries), a test bar (vitest per service
plus one Playwright smoke test per route, ≥ 80% coverage), and a
verification loop: build, lint, test and typecheck must all pass with
zero warnings, and the agent must paste the full terminal output plus a
5-line change summary as proof before calling anything shipped.

## Run

```sh
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

## License

MIT — see [LICENSE](LICENSE).
