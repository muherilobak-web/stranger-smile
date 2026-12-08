# One sentence for a stranger: a small unnoticed kindness that quietly rescued a bad day.
# Written for the make.fun bounty "One sentence that makes a stranger smile".

import os
import re
import sys

SENTENCE = (
    "You held the elevator door with your foot while balancing two coffees, "
    "and that one small kindness let a bad day finally exhale, "
    "so thank you for being the hero of a story you never knew you were in."
)


def validate(sentence):
    """Check the sentence against every rule of the bounty before writing."""
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty or whitespace only")
    if sentence != sentence.strip():
        raise ValueError("sentence must not start or end with whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if any(ord(ch) < 32 for ch in sentence):
        raise ValueError("sentence must not contain control characters")
    if not 1 <= len(sentence) <= 280:
        raise ValueError("sentence must be between 1 and 280 characters")
    # Exactly one sentence-ending mark, and only at the very end.
    if not re.search(r"[.!?]$", sentence):
        raise ValueError("sentence must end with a single sentence-ending mark")
    body = sentence[:-1]
    if re.search(r"[.!?]", body):
        raise ValueError("sentence must contain only one sentence-ending mark")
    # No dotted abbreviations (e.g. "Dr." / "U.S.") hiding a second sentence.
    if re.search(r"\b[A-Za-z]\.", body):
        raise ValueError("sentence must not contain a dotted abbreviation")
    if "http://" in sentence or "https://" in sentence or "www." in sentence:
        raise ValueError("sentence must not contain a link")
    return True


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    validate(SENTENCE)
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
