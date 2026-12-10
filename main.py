"""The Printer Excuse Open.

Writes one line to /output/entry.txt: the printer waited until page 47
of 48 to remember it never liked me.
"""

from pathlib import Path

# One line, 68 characters: inside the 1-160 gate, no padding.
# One beat, no setup: the printer picks the worst possible page to
# reveal it never liked me — a surprise grudge, not a stock jam.
# Verified: 68 chars, one line, UTF-8, no filler.
LINE = "My printer waited until page 47 of 48 to remember it never liked me."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
