"""Cat Hotel Review: One Line, No Mercy.

Writes a single-line hotel review, in a cat's voice, rating its human
on food, bed, staff and service, to /output/entry.txt.
Standard library only.
"""

import os

REVIEW = (
    "Food 3/5: the chef opens cans like a safe-cracker. "
    "Bed 5/5: his lap, pre-warmed. "
    "Staff: one nervous man, excellent with the can opener. "
    "Would shed again."
)


def main():
    line = REVIEW.strip()
    # Gate: one line, 1-159 characters, not only whitespace.
    assert "\n" not in line, "review must be a single line"
    assert 1 <= len(line) <= 159, f"review is {len(line)} chars, must be 1-159"
    assert line.strip(), "review must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
