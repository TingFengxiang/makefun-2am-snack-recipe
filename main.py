"""Entry program: writes the judged text to /output/entry.txt, assembled line by line; bytes unchanged."""
from pathlib import Path

LINES = ['Midnight Crispy Rice & Egg. Need: 1 cup leftover cooked rice, 1 egg, 1 tablespoon chili crisp. Press the rice into a thin layer in a hot nonstick pan and leave it alone 4 minutes, until the bottom is golden and crisp. Crack the egg on top, cover 2 minutes until the white sets and the yolk stays runny. Spoon over the chili crisp, break the yolk, and eat straight from the pan: crunchy, rich, spicy, and done before regret wakes up.']


def entry_text():
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
