"""Best AI Shorts Formula entry: write the formula to /output/entry.txt.

The formula is one compact text (275 characters): a hook template for the
first two seconds, a caption system, a second-by-second retention beat map
and the tool chain, applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".
"""

import os
import stat
import sys

FORMULA = (
    "Hook 0-2s: alarm 06:00, balance up; line 'My AI farmed while I slept.' "
    "Loop: what did it earn? Captions word-by-word, yellow on numbers. "
    "Beats 02:00/03:30/05:00, one line each; re-hook 15s 'then it broke'; "
    "payoff balance now + next question. Chain: CapCut + ElevenLabs, 9:16."
)

MAX_CHARS = 280


def entry_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = FORMULA.strip()
    if not text:
        print("error: formula is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: formula is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read back and verify: exact bytes, UTF-8 length within the gate,
    # and world-readable so the grader (another user) can collect it.
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if len(written) > MAX_CHARS:
        print(f"error: output is {len(written)} bytes, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        print(f"error: output mode is {oct(mode)}, expected 0o644",
              file=sys.stderr)
        return 1
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
