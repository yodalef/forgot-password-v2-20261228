"""Write a one-line password excuse to entry.txt.

The joke depends on a number that was calm when chosen and
less calm at the login screen, so the line is kept short
enough to read in one breath.
"""

import os
from pathlib import Path

ENTRY = (
    "I set my password to my blood pressure so I'd never forget it: "
    "118/76 then, and this login screen keeps pushing it higher."
)
MAX_CHARS = 140


def main() -> None:
    # Guard the 140-character limit here, counting the final newline too,
    # so an overlong edit fails loudly instead of being submitted.
    line = ENTRY + "\n"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit is {MAX_CHARS}"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
