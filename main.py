"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = 'Midnight Crispy Rice & Egg. Need: 1 cup leftover cooked rice, 1 egg, 1 tablespoon chili crisp. Press the rice into a thin layer in a hot nonstick pan and leave it alone 4 minutes, until the bottom is golden and crisp. Crack the egg on top, cover 2 minutes until the white sets and the yolk stays runny. Spoon over the chili crisp, break the yolk, and eat straight from the pan: crunchy, rich, spicy, and done before regret wakes up.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
