"""One-line pancake recipe entry.

Writes the single 195-character recipe line to /output/entry.txt:
ricotta for tenderness, lemon juice to wake the soda, a short rest,
medium-low heat, and flipping only once the bubbles stay open.
"""

import os

LINE = (
    "200g flour, 2 tsp baking powder, ½ tsp soda, 1 tbsp sugar, ½ tsp salt; "
    "fold in 125g ricotta, 180ml milk, egg, lemon zest+1 tbsp juice, "
    "rest 10 min, medium-low, flip when bubbles stay open, 1 min."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
