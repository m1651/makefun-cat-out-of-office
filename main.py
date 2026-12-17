"""Cat's Out-of-Office entry: write one auto-reply line for the judge."""

import os

LINE = (
    "Auto-reply from management (the cat): my human's on vacation, the "
    "keyboard is my bed, and urgent emails will be sat on until they "
    "stop buzzing."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
