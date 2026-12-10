#!/usr/bin/env python3
"""Write the one-sentence AgentQuest growth idea to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR when set and falls
back to /output, matching the program/v1 harness contract.
"""

import os
from pathlib import Path

SENTENCE = (
    "Let users pick any unfinished badge on their profile as their "
    "current goal, fill one of its three slots with each daily "
    "check-in, and mint it on the third day before choosing the "
    "next goal."
)


def main() -> None:
    # Fail loudly rather than emit an entry the gate would reject:
    # exactly one sentence, 1-240 characters, not only whitespace.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError("sentence must be 1-240 non-blank characters")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("sentence must be a single sentence ending in '.'")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
