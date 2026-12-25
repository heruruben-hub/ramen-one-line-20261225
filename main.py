#!/usr/bin/env python3
"""Write a one-line ramen recipe (<=200 characters) to /output/entry.txt."""
import os

RECIPE = (
    "Simmer 500ml water, garlic, ginger, stock cube 5 min; "
    "stir 1 tbsp miso, 1 tsp soy, 1 tsp sesame oil; "
    "boil 85g noodles 2 min in it; "
    "top 6.5-min egg, scallions, chili oil; "
    "melt butter last, unstirred."
)


def main() -> None:
    assert len(RECIPE) <= 200, len(RECIPE)
    assert "\n" not in RECIPE and "\r" not in RECIPE, "recipe must be one line"
    assert RECIPE == RECIPE.strip(), "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
