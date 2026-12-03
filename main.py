#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes the complete recipe as plain text to /output/entry.txt:
exact amounts, step-by-step cooking with times and heat, two
variation ideas, and three tips for a fluffy, golden omelette
that never turns rubbery. Deterministic: same bytes every run.
"""

import os

RECIPE = """Brown-Butter, Sage & Gruyere Omelette
Serves 1, 10 min, 20cm pan.

3 eggs, 1 tbsp creme fraiche, 30g Gruyere grated, 1 shallot sliced, 6 sage leaves, 15g butter, 1 tbsp chives, 1/4 tsp salt, pepper.

1. Beat eggs, creme fraiche and salt 30 sec, just mixed; streaks fine.
2. Melt butter on medium heat 1 min until nutty brown. Fry sage 20 sec till crisp; set aside.
3. Soften shallot in the butter 1 min until golden.
4. Pour in eggs. Medium-low heat: stir slowly 20 sec, then rest 30 sec, tilting the pan.
5. Scatter Gruyere and chives on one half. After 20 sec fold, slide onto a plate, rest 30 sec, top with sage.

Variation 1 - Jamon & manchego: 30g manchego for Gruyere, 2 slices jamon, 2 tbsp piquillos.
Variation 2 - Green goddess: 40g wilted spinach, squeezed dry, 30g feta, lemon zest, dill.

Tip 1 - Medium-low heat only; high heat makes rubber.
Tip 2 - Pull off the heat while the top is still wet; leftover heat finishes it.
Tip 3 - Don't over-beat; pale streaks keep it fluffy."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
