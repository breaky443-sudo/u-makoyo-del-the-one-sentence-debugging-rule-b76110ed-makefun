#!/usr/bin/env python3
"""The One-Sentence Debugging Rule: make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

ENTRY = "When a test fails once and passes on retry, stop rerunning it and wipe the shared state \u2014 the flake is a leak, not luck."

# Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Assert before writing so a bad
# revision fails loudly here instead of at the grader.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails the gate"

def write_entry(text):
    """Write text to $MAKEFUN_OUTPUT_DIR/entry.txt, mode 0644."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path

def main():
    print(write_entry(ENTRY))

if __name__ == "__main__":
    main()
