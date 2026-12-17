# The Perfect Iced Matcha Latte in Grams

![make.fun](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)
![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/rsronihasan5/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0-entry/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/rsronihasan5/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0-entry/reward.svg)

Entry for the make.fun competition:
https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0

Also: https://make.fun/c/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0

## What it does

`main.py` (Python standard library only, deterministic) writes one short
iced matcha latte recipe to `/output/entry.txt`. The recipe is 496
characters, inside the 1-500 character gate, and the program validates
that gate plus the required elements (ceremonial matcha, water, milk,
sweetener, whisking, layering, temperature tip) before writing, failing
loudly instead of emitting a bad file.

## The recipe

Perfect Iced Matcha Latte — 1 glass
4g ceremonial matcha, 60g water at 75°C, 150g cold whole milk, 10g honey, 120g ice.
Sift matcha into a bowl, add water, whisk fast in a W motion 20–30 seconds until glossy and frothy with no clumps. Stir in honey until dissolved.
Fill a glass with ice, pour in milk, then slowly pour matcha over the back of a spoon so it layers green over white. Stir before drinking.
Tip: never use boiling water. At 75°C matcha stays sweet and vivid; hotter makes it bitter.

## Why these ratios

- **4g matcha to 60g water (1:15)** is a standard usucha-strength whisk:
  concentrated enough to stay vivid green and flavour-forward once it
  meets milk and melting ice, thin enough to whisk smooth without a
  paste stage.
- **150g cold whole milk** gives a matcha-to-milk balance where the tea
  leads and the milk rounds it; much more milk washes the colour and
  flavour out, much less turns the drink grassy and harsh.
- **10g honey** is roughly two teaspoons — clearly sweet against 4g of
  matcha without masking it. It dissolves in the warm whisked matcha,
  which granulated sugar in a cold glass would not.
- **120g ice** fills a tall glass and chills without instantly diluting;
  the drink is built to be stirred and drunk before the melt thins it.
- **75°C water** is the one tip: ceremonial matcha scorched with boiling
  water turns bitter and dull; around 70-80°C keeps its natural
  sweetness and bright colour.

## Method notes

Sifting first is what prevents clumps — matcha is electrostatically
clumpy, and no amount of whisking fully fixes unsifted lumps. The fast
W (or M) whisking motion with a bamboo chasen, or a small milk frother,
builds the glossy foam that signals a smooth suspension. Layering is
milk first over ice, then matcha poured slowly over the back of a spoon,
so the denser green tea floats as a clean band before stirring.

## Run it

```sh
python3 -P -s main.py            # writes /output/entry.txt
python3 -P -s main.py /tmp/out   # local check: writes /tmp/out/entry.txt
```

## Files

- `main.py` — the entrypoint; writes the recipe, validates the gate.
- `NOTES.md` — candidate variants, ratio reasoning, strict judging.
- `LICENSE` — MIT.
