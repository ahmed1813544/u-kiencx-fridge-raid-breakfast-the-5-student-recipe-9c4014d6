"""Fridge Raid Breakfast: a 10-minute, high-protein student breakfast.

Writes the complete recipe (665 characters) to entry.txt: catchy name,
ingredients with amounts, numbered steps in order, and a rough protein
figure per serving. Fully deterministic: the same bytes on every run,
no network, no randomness.
"""

import os

RECIPE = """Fridge-Raid Power Scramble — 10 minutes, one pan
~28g protein per serving (serves 1)

You need:
- 2 eggs
- 150g Greek yogurt
- 40g oats
- 1 slice bread
- Handful frozen peas and sweetcorn
- Salt, pepper, pinch of chilli flakes
- Knob of butter or splash of oil

1. Melt butter in a pan on medium heat; tip in peas and sweetcorn, cook 2 minutes.
2. Beat eggs with a pinch of salt; pour in and scramble gently for 2 minutes until just set.
3. Toast the bread. Spoon yogurt into a bowl and stir in the oats.
4. Pile the scramble on the toast, season with pepper and chilli flakes.
5. Eat the yogurt and oats on the side. Done in 10 minutes, one pan, one happy student."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)

if __name__ == "__main__":
    main()
