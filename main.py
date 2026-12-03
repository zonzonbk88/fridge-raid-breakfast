#!/usr/bin/env python3
"""Fridge Raid Breakfast — One-Pan Oaty Egg Scramble.

Writes the final recipe text to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. local testing).
"""

import os

ENTRY = """One-Pan Oaty Egg Scramble
The breakfast that eats like a full fry-up and cooks in ten flat — oats go in the pan, not in a bowl.

Serves 1 · 10 minutes · 1 pan · ~22 g protein

Ingredients
- 2 eggs
- 40 g rolled oats
- 100 g frozen mixed veg
- 20 g grated cheese
- 1 tsp oil
- Salt, pepper and chilli flakes

Steps
1. Heat the oil in a pan over medium heat. Tip in the frozen veg and fry 2 minutes until thawed and sizzling.
2. Stir in the oats and 2 tablespoons of water. Cook 1 minute until the oats soften and cling to the veg.
3. Push everything to one side. Crack in the eggs and scramble them for 2 minutes until just set.
4. Fold the eggs through the oats and veg. Scatter the cheese over the top, cover with a plate, 1 minute until melted.
5. Season with salt, pepper and chilli flakes. Eat straight from the pan.

Protein: 2 eggs (12 g) + oats (5 g) + cheese (5 g) = ~22 g per serving.
"""


def main() -> None:
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
