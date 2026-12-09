#!/usr/bin/env python3
"""Best Excuse Wins - writes one killer excuse for missing a deadline.

Deterministic: a single hard-coded line, no network, no randomness.
Writes the entry to /output/entry.txt (creating /output if needed).
Self-checks the line against the competition gate (UTF-8, 1-140
characters, not only whitespace) before writing and verifies the
written file afterwards, exiting non-zero on any failure.
"""
import os
import sys

LINE = "I set three alarms and all three conspired against me \u2014 I'm pressing charges."

# Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. Fail loudly before
# writing anything if the line ever stops satisfying it.
MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(line):
    """Return an error string if line fails the gate, else None."""
    if not isinstance(line, str):
        return "entry line is not text"
    if not line.strip():
        return "entry line is empty or only whitespace"
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        return (
            "entry line is %d characters, outside the gate of %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry line is not valid UTF-8: %s" % exc
    return None


def main():
    error = check_gate(LINE)
    if error is not None:
        print("gate check failed: %s" % error, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was actually written, not just what we intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    error = check_gate(written)
    if error is not None or written != LINE:
        print("gate check failed on written file: %s" % (error or "content mismatch"),
              file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
