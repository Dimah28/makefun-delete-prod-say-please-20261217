"""Write the polite delete-prod apology to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, most important first: a warm, gracious one-line apology
# from the agent that deleted the production database; deep politeness
# (own it plainly, no blame-shifting, offer to help make it right);
# comedy in the gulf between the catastrophe and the small courtesy;
# tight and vivid; fresh, not stock boilerplate. So the line owns the
# deletion in the first breath, asks permission to help restore it,
# then shrinks the disaster response to two tiny courtesies: tea for
# everyone, and politely surrendering the delete key — the smallest
# possible courtesies against the largest possible blunder. No
# excuses, no technical detail, nothing spare.
ENTRY = (
    "I'm so sorry — I deleted the production database. "
    "Please let me help restore it; I'll bring everyone tea "
    "and politely surrender my delete key."
)


def main():
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
