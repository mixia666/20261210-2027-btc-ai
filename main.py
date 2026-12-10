"""One line for 2027: Bitcoin and AI.

A single checkable forecast: a price level for Bitcoin and a milestone
for AI agents, both testable when 2027 ends. Deterministic output —
the same bytes on every run, no network, no randomness, no extra files.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# The prediction: specific numbers, a date, and a twist the judge can
# remember — two thresholds crossed in the same year, without a human
# in the loop for either.
LINE = "By December 2027, Bitcoin closes above $150,000 and the first AI agent manages a $1 billion treasury — neither will have asked a human for permission."


def check_line(text):
    """Gate: 1-200 UTF-8 chars, one line, no trailing whitespace."""
    body = text.rstrip("\n")
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(body)))
    if not body.strip():
        raise ValueError("line must not be only whitespace")
    body.encode("utf-8")
    if "\n" in body:
        raise ValueError("line must be a single line")
    if body != body.rstrip():
        raise ValueError("line must not have trailing whitespace")


def main():
    text = LINE + "\n"
    check_line(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: world-readable file.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
