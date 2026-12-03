"""Fridge Raid Breakfast entry: write the recipe to /output/entry.txt.

The recipe is a 10-minute, one-pan, high-protein student breakfast built
only from basic-fridge staples: eggs, bread, frozen spinach and cheddar.
Protein is an honest rough sum: 3 eggs ~18g, 40g cheddar ~10g, 1 slice
bread ~4g, spinach ~1.5g, totalling about 33g per serving.
"""

import os

RECIPE = """The 8:59 Scramble - Cheesy Spinach Eggs on Toast
10 minutes - 1 pan - ~33g protein - serves 1 - about $1.20
Buttery eggs, salty melted cheddar and a pinch of chilli on crisp toast. The spinach wilts into the eggs, so nothing to pick out and no extra pan to wash.

Ingredients
- 3 eggs
- 1 slice of bread
- 50g frozen spinach (a big handful)
- 40g grated cheddar
- 1 tbsp butter
- Pinch of chilli flakes, salt and pepper

Steps
1. Drop the bread in the toaster. Melt the butter in a pan over medium heat.
2. Tip in the spinach and cook 2 minutes, until wilted and the water is gone.
3. Beat the eggs with a pinch of salt, pour over the spinach and stir slowly.
4. When the eggs are just set but still glossy, kill the heat and fold in the cheddar and chilli flakes.
5. Pile onto the toast, crack over black pepper, and eat standing up - your 9am starts in nine minutes.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        import tempfile
        path = os.path.join(tempfile.mkdtemp(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)

if __name__ == "__main__":
    main()
