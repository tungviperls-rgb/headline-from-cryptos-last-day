"""make.fun entry: The Headline From Crypto's Last Day.

Prints one line only — the newspaper headline from crypto's last
day — and writes the same line to entry.txt in the output directory
so the judge can grade the file as well as stdout.
"""

import os
from pathlib import Path

LINE = "CRYPTO DIES AT 17: SURVIVED BY 40,000 COINS NOBODY CAN PRONOUNCE AND ONE MAN STILL BUYING THE DIP"

# The brief judges exactly one line: fail loudly rather than ever
# print a line that wraps into two.
assert "\n" not in LINE, "the entry must be exactly one line"
# A newspaper headline is one clean line: no stray whitespace at
# either end, and this obituary-style headline must carry its "DIES"
# kicker — without it the line is not the headline it claims to be.
assert LINE == LINE.strip() and "DIES" in LINE, "headline must be one clean line with its kicker"


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
