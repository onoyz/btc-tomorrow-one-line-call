"""BTC Tomorrow: the sharpest one-line call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close
for tomorrow plus the catalyst that gets it there. The setup is a
downtrend into the weekend, MVRV under 1, and Friday's low left
undefended above thin weekend books.
"""

import os

LINE = (
    "BTC closes tomorrow at $45,318: with MVRV at 0.92 and Friday's "
    "$45,620 low undefended, thin weekend books let one 400-BTC "
    "market sell sweep the stops."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Entry written: {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
