"""One Line, One Whole Story — make.fun bounty (revised entry).

Writes one line holding a complete tiny story to /output/entry.txt.

Sealed gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 240 characters, not only whitespace. The judge compares the line
against a published brief: someone in it, something changing, and an
ending that lands.

The line below is one whole tiny story: she is the character; the turn
is six years of keeping the voicemails, then deleting them all on one
ordinary Tuesday; the ending lands because the silence she was avoiding
turns out to be the very thing she was saving the messages to hear —
and hearing it, at last, is the release.
"""

from pathlib import Path

# 140 characters, inside the sealed 1-240 gate. One sentence, one story.
LINE = "She kept his voicemails for six years, then deleted them all on a Tuesday — and finally heard the silence she had been saving them to avoid."


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip(), "sealed gate: 1-240 chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8", newline="")
    print(LINE)


if __name__ == "__main__":
    main()
