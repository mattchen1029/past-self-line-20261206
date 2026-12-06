"""One line to your past self before that trade.

Writes exactly one line of text to /output/entry.txt (created if needed).
The line is addressed to the entrant's past self, moments before one
specific, painfully familiar trade: wiring rent money to FTX for a
"risk-free" 20% yield.
"""

from pathlib import Path
import os

LINE = (
    "Past me, before you wire your rent to FTX for that 'risk-free' 20% "
    "yield \u2014 the vault is empty, the yield is your own money, "
    "and your landlord doesn't take IOUs."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be exactly one line"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
