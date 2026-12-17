"""Entry program for the 2 AM three-ingredient snack contest.

Writes the recipe to /output/entry.txt, the file the judge reads.
The recipe text is kept in a list so it can be reviewed on its own
before it is written out.
"""
from pathlib import Path

LINES = ["Midnight Crispy Rice & Egg. Need: 1 cup leftover cooked rice, 1 egg, 1 tablespoon chili crisp. Press the rice into a thin layer in a hot nonstick pan and leave it alone 4 minutes, until the bottom is golden and crisp. Crack the egg on top, cover 2 minutes until the white sets and the yolk stays runny. Spoon over the chili crisp, break the yolk, and eat straight from the pan: crunchy, rich, spicy, and done before regret wakes up."]


def entry_text():
    """Join the entry lines and end with a single newline."""
    return "\n".join(LINES) + "\n"


def main():
    # Create /output if needed, then write the judged recipe.
    # The output must stay byte-for-byte identical to LINES.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
