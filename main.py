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


def main():
    # Guard the gate the sealed scorer enforces: 1 to 120 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 119 characters.
    assert 1 <= len(LINE) <= 119, "entry line outside 1-119 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 120, "entry.txt outside 1-120 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
