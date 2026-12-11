"""BTC Tomorrow: the sharpest one-line call — exact close plus catalyst."""

LINE = "BTC closes tomorrow at $45,318: with MVRV at 0.92 and Friday's $45,620 low undefended, thin weekend books let one 400-BTC market sell sweep the stops."

def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
