# Build notes — The Perfect Iced Matcha Latte in Grams

Gate: `/output/entry.txt`, UTF-8, 1-500 characters.
Judge criteria, in order: (1) on-subject short DIY recipe in grams with
ceremonial matcha, water, milk, sweetener, whisking + layering steps and
one temperature/ratio tip; (2) clear gram quantities making a balanced
drink; (3) short and simple, no unnecessary ingredients or steps;
(4) whisking and layering explained in clear order; (5) one specific,
accurate temperature or ratio tip.

## Ratio sanity check (before drafting)

- Ceremonial matcha serving: 2g is a light bowl of usucha; café iced
  lattes use about 3-5g so the tea survives milk + ice melt. 4g is the
  strong-but-balanced point.
- Whisking water: roughly 1:10 to 1:15 matcha-to-water for a smooth
  suspension. 4g in 60g (1:15) whisks frothy without a paste stage;
  4g in 40g is thicker and harder to de-clump at home.
- Milk: 120-180g for one glass. 150g keeps matcha first; 200g+ makes a
  pale, milky drink where 4g matcha disappears.
- Sweetener: 8-15g honey/syrup is the usual café band. 10g reads as
  lightly sweet, not dessert.
- Water temperature: 70-80°C is the accepted ceremonial range; boiling
  water scorches it bitter. 75°C is the safe middle and memorable.
- Ice: about 100-150g fills a tall glass. 120g chills fast, melts slow
  enough to finish the drink at strength.

## Candidate variants drafted

### V1 — light / milky
"2g ceremonial matcha, 40g water at 80°C, 200g cold milk, 15g honey,
150g ice. Whisk matcha and water until frothy, stir in honey, pour over
ice and milk. Tip: 80°C max or it turns bitter."
Strict judge: accurate but weak — 2g in 200g milk + ice is pale and
watery; loses on criterion 2 (balanced) to any café-strength recipe.

### V2 — extra strong
"6g ceremonial matcha, 50g water at 70°C, 120g milk, 8g honey, 100g
ice. Sift, whisk to a thick foam, sweeten, layer over iced milk. Tip:
keep water at 70°C for sweetness."
Strict judge: 6g is a double dose — expensive, grassy, caffeine-heavy
for a home recipe; thick whisk is harder to make smooth. Criterion 2/4.

### V3 — paste method
"4g matcha, 20g water at 75°C whisked to a paste, then 40g more water,
150g milk, 10g honey, 120g ice..."
Strict judge: paste-first is a real technique but adds a step and a
second water quantity to track; criterion 3 (simple) and 4 (no
guessing) both suffer for a home barista. Rejected for complexity.

### V4 — sugar version
"4g ceremonial matcha, 60g water at 75°C, 150g milk, 10g sugar, 120g
ice. Sift, whisk W-motion 30 seconds, stir sugar into warm matcha,
layer over iced milk. Tip: 75°C, never boiling."
Strict judge: nearly the winner. Honey edges sugar: it dissolves
instantly in warm matcha and its flavour suits ceremonial tea; sugar
risks grit if stirred late. Kept as backup.

### V5 — ratio-tip version
Same build as final, but tip = "Tip: keep 1 part matcha to 15 parts
water (4g:60g) — thicker clumps, thinner tastes washed out."
Strict judge: accurate and specific, but the temperature tip prevents
the single most common home mistake (boiling water = bitter matcha),
so it improves more drinks. Temperature tip wins criterion 5.

### V6 — oat milk / garnish version
Added oat milk swap, vanilla, dusting of matcha on top.
Strict judge: judge brief says extra ingredients/garnish for its own
sake does not count; criterion 3 explicitly punishes it. Rejected.

### V7 — final (submitted text, 496/500 chars)
"Perfect Iced Matcha Latte — 1 glass
4g ceremonial matcha, 60g water at 75°C, 150g cold whole milk, 10g honey, 120g ice.
Sift matcha into a bowl, add water, whisk fast in a W motion 20–30 seconds until glossy and frothy with no clumps. Stir in honey until dissolved.
Fill a glass with ice, pour in milk, then slowly pour matcha over the back of a spoon so it layers green over white. Stir before drinking.
Tip: never use boiling water. At 75°C matcha stays sweet and vivid; hotter makes it bitter."

Why it wins pairwise:
1. On subject: all four required ingredients in grams, whisking and
   layering steps, exactly one tip, nothing extra.
2. Balanced grams: 4/60/150/10 with 120g ice is café strength that
   survives dilution; every quantity is a round, scale-friendly number.
3. Short/simple: four short blocks — ingredients, whisk, layer, tip.
   Uses the full character budget (496/500) on useful detail only:
   sifting, W motion, timing, spoon layering, stir-before-drinking.
4. Clear order: sift -> water -> whisk -> sweeten -> ice -> milk ->
   slow pour over spoon -> stir. No step needs guessing; the visual
   cue "green over white" confirms the layer worked.
5. One sharp tip: 75°C, never boiling, with the reason (sweet/vivid vs
   bitter) — specific, accurate, and fixes the commonest failure.

## Risks checked

- Ice listed in grams: ice is implied by "iced" and quantifying it
  helps balance; it is not a garnish or extra flavour ingredient.
- "Whole milk" specified: fat carries matcha flavour; skim reads thin.
- Honey dissolved in warm matcha, not cold milk: no grit, even sweet.
- No trailing newline in the entry text; 496 Unicode code points.
- Deterministic program, stdlib only, validates gate before writing.
