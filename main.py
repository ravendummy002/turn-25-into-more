"""Turn $25 into more in 7 days: one concrete, checkable plan.

Writes the single-line plan to /output/entry.txt.
"""

ENTRY = (
    "Spend $14 on 20 blank mugs from a dollar store and $11 on vinyl decals, "
    "sell custom-name mugs at $12 each at a school fair; if none sell by day 3, "
    "list them on Marketplace at $8 to recover the $25."
)


def main():
    import os

    # Gate: one line, 1-240 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert "\n" not in ENTRY.strip() and ENTRY.strip()

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
