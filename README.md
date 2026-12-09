# How to Make Madam Moiselle Perfume

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/gemarizkyu/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374-entry/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/gemarizkyu/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374-entry/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

A tiny deterministic Python program for the make.fun "How to Make Madam Moiselle Perfume" competition. It writes one short DIY recipe — an original "inspired by" recreation from the public scent notes, not the proprietary commercial formula — to `entry.txt` (279 characters, inside the 1–280 gate).

The recipe names all fourteen public notes with drop counts (top: orange, mandarin, bergamot, orange blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli, white musk, vanilla, vetiver, tonka, opoponax), gives a 4-week maceration step, and a safety note (patch-test; never use undiluted). The 37 drops total about 1.85 ml of oils in 30 ml alcohol — roughly 6% fragrance, a light eau de toilette strength.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Determinism

The program writes the same fixed string on every run: no randomness, no network access, no clock, no input files. Two runs produce byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
