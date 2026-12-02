#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — writes the recipe to /output/entry.txt
(or ./entry.txt as a local fallback)."""
import os

ENTRY = """ONE-POUND BANANA CAKE

Beat 1 lb (454 g) butter with 1 lb (454 g) sugar until pale, 4-5 min. Beat in 4 eggs (1 lb, 454 g) one at a time. Mash 1 lb (454 g) very ripe bananas with vanilla; fold in. Sift in 1 lb (454 g) flour, 1 tsp baking powder and salt; fold until just combined.

Tip into a buttered 23 cm round tin. Bake at 180C (350F) 55-65 min until deep gold, top springs back, skewer comes out with moist crumbs. Cool 10 min in tin, then rack it.

Still warm, it smells of toffee and banana; the first slice never makes it to a plate.

VARIATIONS: (1) Chocolate-chip walnut: fold in 100 g dark chocolate chips, 80 g walnuts. (2) Banoffee: poke the warm cake, pour over toffee sauce, top with whipped cream.

TIPS: (1) Moist crumb: use bananas almost black; their sugars keep it damp for days. (2) Even rise: cream butter and sugar until pale - trapped air lifts it. (3) Banana flavour: mash coarse, not smooth; add a pinch of salt - chunks and salt make it sing."""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = "entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
