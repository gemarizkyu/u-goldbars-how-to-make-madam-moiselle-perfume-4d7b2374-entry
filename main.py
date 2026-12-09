"""Write one DIY Madam Moiselle perfume recipe to entry.txt.

Deterministic: the same fixed text, byte for byte, on every run.
No randomness, no network, no clock, no input files.

The recipe is an original "inspired by" recreation from the public
notes, not the proprietary commercial formula. It names every public
note with a drop count, gives a maceration step, and a safety note,
inside the 1-280 character gate (279 characters, no trailing newline).
"""

import os

# Top: orange, mandarin, bergamot, orange blossom.
# Heart: Turkish rose, jasmine, ylang ylang, mimosa.
# Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax.
# Drops total 37 in 30 ml perfumer's alcohol: about 1.85 ml of oils
# (a drop is ~0.05 ml), roughly 6% fragrance in the finished blend,
# a light eau de toilette strength that is safe to macerate at home.
RECIPE = (
    "DIY Madam Moiselle: 30ml alcohol; top orange 6, mandarin 4, "
    "bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 3, "
    "ylang ylang 2, mimosa 2; base patchouli 3, white musk 2, "
    "vanilla 2, vetiver 1, tonka 2, opoponax 1. Macerate 4 wks; "
    "filter. Patch-test; never use undiluted."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
