#!/usr/bin/env python3
"""Donut Duel entry: write one complete high-protein donut recipe to /output/entry.txt.

Python 3 standard library only. The recipe is a single string literal below;
the program writes it verbatim so the graded text is exactly what was authored.
"""

import os

RECIPE = """GOLDEN CLOUD DONUTS - 1 kg high-protein flour, ~35.
Flour 1000g; instant yeast 12g; sugar 120g; eggs 2 large; warm milk 450ml (38C); soft butter 80g; salt 12g.
1. Bloom: stir yeast + 1 Tbsp sugar into warm milk; rest 10 min till foamy.
2. Mix flour, sugar, salt; add eggs + yeast milk. Knead 8 min till smooth.
3. Work in butter; knead 8 min more till elastic (windowpane). Rest 10 min, covered.
4. Proof 60-75 min, 27C, till doubled.
5. Roll 1.5cm thick; cut 8cm rings. Proof 30-40 min till puffy (poke: springs back slowly).
6. Fry at 175C, 60-75 sec a side, till deep gold. Drain on a rack.
TOPPINGS: (a) Vanilla glaze: 150g icing sugar + 3 Tbsp milk + 1 tsp vanilla; dip warm. (b) Cinnamon sugar: 100g sugar + 2 tsp cinnamon; toss warm.
TIPS: 1. Hold oil at 175C - cooler oil soaks in, donuts turn greasy; fry 3-4 at a time. 2. Never over-proof the second rise or rings collapse in the oil. 3. Keep dough covered so it never dries; store cooled donuts airtight, soft 2 days."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote %s (%d characters)" % (OUTPUT_PATH, len(RECIPE)))


if __name__ == "__main__":
    main()
