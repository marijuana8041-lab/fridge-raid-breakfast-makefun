#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe.

Writes one complete 10-minute, high-protein breakfast recipe
(<=1000 chars) to /output/entry.txt: catchy name, ingredients with
amounts and prices, numbered steps, protein per serving. Total cost
stays well under $5, and everything comes from a basic student fridge
with one pan and a hob.
"""

import os

TEXT = """The $2.20 Fridge-Raid Power Plate -- 10 min, ~30g protein, serves 1.
Ingredients: 2 eggs ($0.60), 2 slices bread ($0.30), 1/2 cup rolled oats ($0.15), 1/2 cup plain yogurt ($0.50), 1 banana ($0.25), 1 tbsp peanut butter ($0.20), a knob of butter and a pinch of salt ($0.20). Total: $2.20.
1. Melt the butter in one pan over medium heat; toast the bread 1 minute a side, then set aside.
2. Whisk the eggs with the salt and scramble in the same pan, about 2 minutes, until just set.
3. While the eggs cook, stir the oats into the yogurt and slice the banana on top.
4. Spread peanut butter on the toast, pile on the eggs, and eat the yogurt-oats bowl on the side.
Protein: eggs 12g + yogurt 8g + oats 5g + peanut butter 3g + bread 4g = about 30g. No fancy kit, no waiting, and $2.80 still in your pocket."""


def main():
    # Gate: /output/entry.txt must be 1-1000 chars of UTF-8 text.
    assert 1 <= len(TEXT) <= 1000, f"recipe is {len(TEXT)} chars, must be 1-1000"
    # The $5 budget, checked from the priced ingredients in the text.
    prices = [0.60, 0.30, 0.15, 0.50, 0.25, 0.20, 0.20]
    assert abs(sum(prices) - 2.20) < 0.001 and sum(prices) <= 5.00
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)}-char recipe to {out_path} (total ${sum(prices):.2f}):")
    print(TEXT)


if __name__ == "__main__":
    main()
