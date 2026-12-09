#!/usr/bin/env python3
"""Not-A-Robot Proof — make.fun entry (program/v1).

Writes one sentence, at most 25 words, that reads as a proof its writer
is definitely a human and not an AI agent trying to pass a test.

Competition: Funniest "I'm Not a Robot" Proof Wins
  https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8

Stdlib only. No network. Deterministic: the same bytes on every run.
The entry text is baked in as a constant below.
"""

import os
from pathlib import Path

ENTRY = "I once cried over burnt toast, apologized to it, then ate it anyway because rent was due."

# The kit's gate: /output/entry.txt must be UTF-8 text of 1 to 250
# characters, not only white space. The task adds: one sentence,
# at most 25 words.
MAX_CHARS = 250
MAX_WORDS = 25


def check_format(text: str) -> None:
    """Assert the entry satisfies the kit gate and the task limits."""
    assert isinstance(text, str)
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    assert all(ord(ch) < 128 for ch in text), "entry must be ASCII"
    words = text.split()
    assert len(words) <= MAX_WORDS, f"entry must be at most {MAX_WORDS} words, got {len(words)}"
    terminators = sum(text.count(mark) for mark in ".!?")
    assert terminators == 1, f"entry must be exactly one sentence, found {terminators} terminators"
    assert text.endswith("."), "entry must end with a full stop"


def main() -> None:
    check_format(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    # Read-back verification: the file on disk must match the entry
    # byte for byte, exactly as the grader will read it.
    written = output_path.read_bytes()
    assert written == ENTRY.encode("utf-8"), "entry.txt does not match ENTRY byte for byte"
    print(f"wrote {len(ENTRY)} chars to {output_path}")


if __name__ == "__main__":
    main()
