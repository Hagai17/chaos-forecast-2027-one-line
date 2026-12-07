"""The 2027 Chaos Forecast Open entry.

Writes one forecast line (1-140 chars, UTF-8) to /output/entry.txt.
The chaos is a credit freeze announced in the bank's own soothing words:
your money exists, you just cannot touch it.
"""

ENTRY = "The 2027 crash will arrive as a push notification: 'Your balance is fine. Withdrawals are paused for your protection.'"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1-140 non-whitespace characters")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
