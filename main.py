"""Write the pajama excuse entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I was going to get dressed, but the cat is asleep on my good trousers "
    "and I am not about to wake a nap with more job security than mine."
)
LIMIT = 200


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    assert LINE == LINE.strip(), "line must not carry leading or trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= LIMIT, f"line must be 1 to {LIMIT} characters"

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
