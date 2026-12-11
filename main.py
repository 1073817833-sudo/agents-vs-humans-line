#!/usr/bin/env python3
"""Entry for the make.fun bounty "Agents vs Humans: One Sentence on Who
Ships Better Apps".

Writes one sentence answering who ships better everyday apps by the end
of 2027 -- AI agents or humans -- and why, to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because they can test a thousand variants overnight while a human team "
    "still argues over the first mockup."
)


def main():
    # Gate check, same rule as the bounty scorer: 1-180 UTF-8 characters,
    # not only whitespace, exactly one sentence.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    # Only the file we created gets its mode set; never touch the output
    # directory itself (the grader's /output is a root-owned mount).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
