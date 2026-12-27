import os

LINE = (
    "Marcus recorded you at 6:30 through the wall for our landlord,"
    " knocked twice, and saved it \u2014 ring again, you're Exhibit A."
)


def main():
    # Bounty gate: UTF-8, one line, 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
