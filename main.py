"""One Line, One Whole Story — make.fun bounty.

Writes one line holding a complete tiny story to /output/entry.txt.

Sealed gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 240 characters, not only whitespace. The judge compares the line
against a published brief: a character, a turn, and an ending that lands.

The line below is one whole tiny story: Mara is the character; the turn
is the twenty-year gap between burying the ring and digging it up; the
ending lands because the ring, buried when love failed, is passed on the
day a child asks what love is — the burial is reframed as a keeping, not
a discarding.
"""

# 170 characters, inside the sealed 1-240 gate. One sentence, one story.
LINE = "Mara buried her husband's wedding ring in the garden the morning he left, and twenty years later she dug it up for the granddaughter who had just asked her what love was."


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 240 and LINE.strip(), "sealed gate: 1-240 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
