"""Your Wallet the Day After Payday: One Honest Line: one-line entry.

The wallet's own voice, naming the exact things that emptied it — rent,
the Steam sale — and landing on the contrast: a leather envelope holding
a bus ticket and a coupon for noodles.
"""

import os

LINE = "Payday was yesterday. Rent took half, the Steam sale took the rest, and now I'm a leather envelope holding a bus ticket and a coupon for noodles."

MAX_CHARS = 200

OUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
