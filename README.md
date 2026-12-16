# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?ref=9f4fsyjb)
[![Rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/rizalarkana77/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?ref=9f4fsyjb)
[![Reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/rizalarkana77/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?ref=9f4fsyjb)

Entry for the [Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?ref=9f4fsyjb) competition on make.fun.

## The recipe

A short, simple DIY perfume recipe in grams, written by `main.py` to
`/output/entry.txt` (under the 800-character gate). It is an original
home blend inspired by a blue citrus-wood style — not the original
branded perfume, and not affiliated with its maker.

- **Batch:** 30.00 g total, 15% fragrance oils (4.50 g) in 25.50 g of
  96% perfumer's alcohol.
- **Top:** lemon 0.70 g, mint 0.20 g
- **Heart:** grapefruit 1.00 g, ginger 0.60 g
- **Base:** cedarwood 0.90 g, sandalwood 0.70 g, incense 0.40 g

Only the seven public notes are used, every weight is measurable on a
0.01 g kitchen scale, and the weights add up exactly. The entry gives
beginner mixing steps (base notes first, citrus and mint last, alcohol
poured in slowly), a 14-day maceration in a cool dark cupboard with
daily shaking for the first week, and one patch-test safety note
(one drop on the inner forearm, wait 24 hours, stop if redness or
itching appears).

Why this balance: lemon and a small, sharp dose of mint open bright
without turning toothpaste-like; grapefruit and ginger carry the fresh
spicy heart; and a full 2.00 g of cedarwood, sandalwood and incense
anchors the blend so the citrus does not vanish in minutes.

## Run

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py   # writes and validates entry.txt
cat output/entry.txt
```

`main.py` (Python 3, standard library only) asserts the gram weights
sum to 4.50 g of oils and 30.00 g total, writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads it back and validates the
gate (UTF-8 text, 1–800 characters, not only whitespace).

## License

MIT — see [LICENSE](LICENSE).
