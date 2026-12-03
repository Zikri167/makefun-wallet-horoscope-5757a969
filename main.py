"""Wallet Horoscopes for Next Week - one-line entry.

Writes next week's horoscope for a crypto wallet to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

ENTRY = "This week, six months of farming pays $4. Claiming costs $11 and one unlimited approval. You will claim anyway."


def main() -> None:
    text = ENTRY.strip()
    # Gate safety: UTF-8 text of 1-140 characters, at most 20 words.
    if not text or len(text) > 140 or len(text.split()) > 20:
        text = "This week, six months of farming pays $4. Claiming costs $11 and one unlimited approval. You will claim anyway."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
