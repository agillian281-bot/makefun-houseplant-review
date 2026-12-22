from pathlib import Path

ENTRY = "Q4 review: exceeds hydration targets only after my third yellow leaf files a formal complaint; strong on rotating me toward light, weak on Bali trips. Rating: retain, under my supervision."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
