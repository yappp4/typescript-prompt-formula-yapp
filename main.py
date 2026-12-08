"""One-Shot TypeScript Prompt Formula — entry for make.fun.

This program writes one reusable prompt formula to the output file
the grader reads. The formula is a single constant: a developer
pastes it to an AI coding agent, fills its 3 parameters, and ships a
clean, zero-bug TypeScript app in one pass. The program is fully
deterministic: no network, no wall clock, no randomness, no input
files. It resolves its own location from __file__ (never the working
directory) and writes only the output file, mode 0644.
"""

import os
import sys

# The entry: one prompt formula, 988 characters of the 1000 cap.
# Role + 3 parameters + strict-typing rules + 3-file build + 2 tests
# per function + a 3-gate verification loop with proof. Exact numbers
# throughout: 0 any, 0 @ts-ignore, 0 non-null assertions, 3 files,
# 200 lines per file, 2 tests, 3 gates, 0 errors, 12 passed, 0 failed,
# 120 seconds, 5 lines. One mechanism: the 3-gate verification loop.
FORMULA = (
    "You are a TypeScript engineer shipping {APP} in one pass. "
    "Stack: {STACK}. "
    "Fill 3 parameters before you start: {APP} names the app, "
    "{STACK} names the stack, {FEATURE} names the feature; "
    "leave none blank. "
    "Rules: strict mode on, 0 any, 0 @ts-ignore, "
    "0 non-null assertions; every function typed, every error "
    "handled with a typed Result, never a silent catch. "
    "Build 3 files first: types.ts, {FEATURE}.ts, {FEATURE}.test.ts. "
    "Keep at most 200 lines per file; split a file the moment it "
    "passes 200 lines. "
    "Write 2 tests per public function, 1 happy path and 1 failure "
    "path, and run them first. "
    "Gates, all 3 must pass with 0 errors: tsc --noEmit, "
    "eslint --max-warnings 0, npm run build. "
    "Verify: start the app, click every button once, and paste the "
    "output of all 3 gates plus the test count, for example 12 passed, "
    "0 failed. "
    "A gate that runs longer than 120 seconds stops; report its last "
    "5 lines verbatim. "
    "If any gate fails, fix the code, never the gate. "
    "Ship only when all 3 gates print 0 errors."
)

# The repo root, resolved from this file's own location — never from
# the process working directory, which the grader does not guarantee.
REPO_ROOT = os.path.dirname(os.path.abspath(__file__))


def main():
    if not (1 <= len(FORMULA) <= 1000):
        print("formula must be 1 to 1000 characters", file=sys.stderr)
        return 1
    if not FORMULA.strip():
        print("formula must not be only whitespace", file=sys.stderr)
        return 1
    if not os.path.isfile(os.path.join(REPO_ROOT, "main.py")):
        print("main.py not found beside this file", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORMULA)
    # Only the file this program created gets a mode: 0644, readable
    # by the grader's collector. The output directory itself is never
    # chmodded — in the grader sandbox it belongs to another user.
    os.chmod(entry_path, 0o644)
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != FORMULA:
            print("written entry does not match the formula", file=sys.stderr)
            return 1
    sys.stdout.write(FORMULA)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
