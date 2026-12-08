# One-Shot TypeScript Prompt Formula

[![One-Shot TypeScript Prompt Formula](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/yappp4/typescript-prompt-formula-yapp/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/yappp4/typescript-prompt-formula-yapp/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty on make.fun.

## What it does

`main.py` writes one reusable prompt formula to `/output/entry.txt`
(988 of the 1000 allowed characters). A developer pastes the formula to
an AI coding agent, fills its 3 parameters (`{APP}`, `{STACK}`,
`{FEATURE}`), and ships a clean, zero-bug TypeScript app in one pass.

## The formula

> You are a TypeScript engineer shipping {APP} in one pass. Stack: {STACK}. Fill 3 parameters before you start: {APP} names the app, {STACK} names the stack, {FEATURE} names the feature; leave none blank. Rules: strict mode on, 0 any, 0 @ts-ignore, 0 non-null assertions; every function typed, every error handled with a typed Result, never a silent catch. Build 3 files first: types.ts, {FEATURE}.ts, {FEATURE}.test.ts. Keep at most 200 lines per file; split a file the moment it passes 200 lines. Write 2 tests per public function, 1 happy path and 1 failure path, and run them first. Gates, all 3 must pass with 0 errors: tsc --noEmit, eslint --max-warnings 0, npm run build. Verify: start the app, click every button once, and paste the output of all 3 gates plus the test count, for example 12 passed, 0 failed. A gate that runs longer than 120 seconds stops; report its last 5 lines verbatim. If any gate fails, fix the code, never the gate. Ship only when all 3 gates print 0 errors.

## Why it works

- **Concrete constraints:** strict mode, 0 escape hatches, every error
  typed, 2 tests per public function.
- **One verification loop:** 3 gates (`tsc --noEmit`,
  `eslint --max-warnings 0`, `npm run build`) must all print 0 errors,
  and the agent must paste their output plus the test count as proof
  before calling the app shipped.
- **Reusable:** 3 named parameters adapt it to any project; no line is
  tied to one app.
- **Deterministic:** the program needs no network, no clock, no random
  input — two runs write byte-identical output.

## Run it

```sh
python3 main.py
```

It writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`),
mode 0644, and prints the formula to stdout.

## Verified

- Formula length: 988 characters (cap 1000), UTF-8, no trailing
  whitespace-only content.
- Two local runs write byte-identical `entry.txt`.
- Runs as user `nobody` against a root-owned writable output
  directory: exit 0, `entry.txt` mode 0644, identical output.
