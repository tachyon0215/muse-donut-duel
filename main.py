#!/usr/bin/env python3
"""Write the Donut Duel entry recipe to /output/entry.txt.

Recipe design (for 1 kg high-protein flour): about 54% effective
hydration (380g milk + the water in 200g eggs and 80g butter),
instant yeast 1.4%, salt 1.8%, sugar 10% and butter 8% of flour -
workable proportions for a soft, well-risen enriched donut dough.
A 20-minute rest and a windowpane knead suit strong flour.
"""
import os

TEXT = """Fluffy Vanilla Donuts (1 kg high-protein flour, makes 28)
Dough: flour 1000g, instant yeast 14g, sugar 100g, salt 18g, eggs 200g (4, beaten), warm milk 380g (35C), soft butter 80g, vanilla 5g.
1 Mix flour, yeast, sugar; add eggs, milk, vanilla. Knead 8 min, rest 20 min (strong flour needs it).
2 Add salt, knead 5 min; add butter in 3 parts, knead 7 min to a smooth windowpane.
3 Proof covered at 26C, 60 min, until doubled.
4 Roll to 1.5cm; cut 8cm rings (3cm hole) onto parchment squares.
5 Proof 35-45 min at 26C until puffy; a dent springs back slowly.
6 Fry at 175C, 60-75 sec per side, small batches; drain on a rack, not paper.
Glaze 1 vanilla: icing sugar 200g, milk 45g, seeds of 1 vanilla pod; dip warm tops.
Glaze 2 chocolate: chocolate 150g, butter 20g, milk 30g; melt, dip, set 10 min.
Tips: 1 Hold oil at 170-180C: cooler soaks in, hotter leaves raw centres. 2 Proof until puffy only, or rings collapse and drink oil. 3 Butter late keeps crumb soft; rack-cool, seal, eat in 24h."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    print(f"wrote {path}: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
