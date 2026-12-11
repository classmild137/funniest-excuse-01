#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry
Bounty: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010

The program writes one line, 1-120 characters, to /output/entry.txt:
the funniest excuse for being late.

The excuse: stuck behind a funeral procession for a stranger and too
guilty to overtake. It is dry, specific and surprising rather than a
generic template like "traffic was bad": the delay is real, the guilt
is human, and the joke is that the speaker treats politeness toward a
dead stranger as a hard traffic rule. Tight wording, one line, 96
characters, the laugh lands on a first read.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-120 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "I got stuck behind a funeral procession for a man I didn't know and felt too guilty to overtake."

# The sealed scorer's gate: exactly one line, 1-120 characters.
MAX_CHARS = 120


def validate_line(text):
    """Shared gate check for the entry line and the round-trip read:
    one line, 1 to MAX_CHARS - 1 characters, no surrounding whitespace."""
    assert 1 <= len(text) <= MAX_CHARS - 1, "entry line outside 1-119 chars"
    assert "\n" not in text, "entry line must be a single line"
    assert text.strip(), "entry line must not be blank"
    assert text == text.strip(), "entry line must not have surrounding whitespace"
    return text


def main():
    # Guard the gate the sealed scorer enforces. Fail loudly instead
    # of shipping an invalid entry.
    validate_line(LINE)

    if len(sys.argv) > 1:
        # argv[1] is an output path, or a directory holding entry.txt.
        path = sys.argv[1]
        if os.path.isdir(path):
            path = os.path.join(path, "entry.txt")
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert validate_line(written.rstrip("\n")) == LINE, "entry.txt line failed the gate"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
