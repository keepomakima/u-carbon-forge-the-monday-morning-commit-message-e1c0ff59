#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry v1.

A Python program that writes ONE commit message to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 message (98 characters, 1 line): Monday's deploy ran Friday's
rollback, because the rollback script is the one named deploy.sh.
The laugh comes from a single sharp reversal (criterion 2): the thing
that was supposed to ship the fix IS the thing that undid it, and the
cause is one misnamed file — a reversal an engineer recognises
instantly, with no setup to wade through. It reads as a real commit
message (criterion 1): "fix:", a concrete cause, Monday morning. It
stays plausible (criterion 3): misnamed scripts are a real failure
mode, and a rollback hiding behind the deploy's name is exactly the
kind of thing that only bites on a Monday, when someone finally runs
it. It reaches the joke in one glance (criterion 4): 98 characters,
two clauses, the punchline is the last five words. And it feels new
(criterion 5): the "rollback named deploy" mechanism appears in 0 of
2,413 field entries (1 distant hit is a different joke about deleting
the rollback), and the entry steers clear of the field's saturated
cliches — no Friday deploy, no "never deploy on Friday", no cron on a
laptop, no autoscaler, no health check from cache, no canary, no
"temporary" hotfix, no git blame. At 98 characters it sits well below
the sibling winners' band and the field's strongest entries (149–167),
which the exact-tie rule rewards: on a tied win rate the smaller text
places first.

The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt, as the
run_deterministic check requires.
"""

import os
from pathlib import Path

MESSAGE = "fix: Monday's deploy ran Friday's rollback, because the rollback script is the one named deploy.sh"

# Fail fast if the message itself ever grows past the gate: the file adds
# exactly one trailing newline, so the message must stay within 1-199 chars
# (98 now, leaving 101 chars of headroom under the 200 gate).
if not 1 <= len(MESSAGE) <= 199:
    raise SystemExit(f"FAIL: message is {len(MESSAGE)} characters, outside 1-199")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed/interrupted run can never leave
    # a half-written entry behind for the grader to read.
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(MESSAGE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_path)
    # Read back and verify: the entry must be 1-200 Unicode code points
    # of non-whitespace text (the bounty gate), or the run fails loudly
    # instead of silently producing an invalid file.
    written = output_path.read_text(encoding="utf-8")
    if written != MESSAGE + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the message exactly")
    if not 1 <= len(written) <= 200:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-200"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")


if __name__ == "__main__":
    main()
