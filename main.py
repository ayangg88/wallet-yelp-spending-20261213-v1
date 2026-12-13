"""A wallet reviews its owner like a disappointed restaurant customer.

The joke is in the contrast between what the money was meant to buy and
what it actually bought: calm that never arrives, because the meditation
subscription survives only through failed attempts to cancel it, and
hospitality that never happens, because a second air fryer is justified
by imaginary guests. Two stars feels generous. The wallet has seen every
receipt, so by the end it stops sounding like storage for cash and starts
sounding like the only honest observer in the house.
"""

from pathlib import Path


ENTRY = (
    '★★☆☆☆ He still pays $14.99 a month for a meditation app he opens '
    'only to cancel, and just bought a second air fryer "for guests." '
    'I am not a wallet, I am a witness.'
)


def main() -> None:
    # The review goes to the standard entry file, newline included.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
