# Golden Cloud Donuts — Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Hasanrdp/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Hasanrdp/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, written for a
beginner: exact amounts for flour, yeast, sugar, eggs, milk, butter and
salt; kneading, proofing and frying steps with times and temperatures; two
topping variations; and three fail-proof tips for donuts that are not
greasy, rise fully and stay soft.

## How it works

`main.py` (Python 3.13, no dependencies) writes the recipe as UTF-8 text
to `/output/entry.txt` and checks it against the gate before writing:
1–1000 characters, not only whitespace. The output is deterministic —
every run writes the same 998 bytes (sha256 pinned in `main.py`).

## The recipe at a glance

- **Dough (1,876 g total):** 1000 g high-protein flour, 11 g instant
  yeast, 120 g sugar, 15 g fine salt, 3 eggs (150 g), 480 g warm whole
  milk (35°C), 100 g soft unsalted butter.
- **Baker's percentages:** yeast 1.1%, sugar 12%, salt 1.5%, butter 10%,
  hydration 63% (milk + eggs) — all in workable proportion for a strong
  flour, and 28 × 67 g pieces add up exactly to the dough weight.
- **Method:** knead 8 min, work in the butter, knead 8 min more; bulk
  proof 60–90 min at 26–28°C until doubled; shape rings, proof 30–40 min;
  fry at 175°C, 90 seconds a side.
- **Toppings:** vanilla glaze, and cinnamon sugar.
- **Tips:** hold the oil at 175°C; never rush the proof; fry a few at a
  time and cool on a rack.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set).
