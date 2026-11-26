"""Write the internet in one word to entry.txt."""

import os
from pathlib import Path

WORD = "brainrot"


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1-30 chars, a single word.
    assert WORD.isalpha() and 1 <= len(WORD) <= 30, "word must pass the gate"
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
