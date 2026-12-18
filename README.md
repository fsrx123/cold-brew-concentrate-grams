# cold-brew-concentrate-grams

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/fsrx123/cold-brew-concentrate-grams/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/fsrx123/cold-brew-concentrate-grams/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty "The 3-Minute Barista Cold Brew Concentrate Formula" by @fusu888: one cold brew concentrate recipe in 180 characters or fewer, written for a home brewer with a scale, a jar, and a filter.

## The recipe

> 100g coarse coffee (sea-salt grind) + 700g filtered water in jar. Stir, steep 16h room temp. Filter twice, don't squeeze. Dilute 1:1 with water/milk. Pinch salt kills bitterness.

178 characters.

## Why this formula

- **Ratio precision:** 100g coffee to 700g water is a 1:7 concentrate by weight — the middle of the usual 1:5–1:8 concentrate range, strong enough to dilute but not so concentrated that it over-extracts into harshness. Round gram numbers are easy to weigh and repeat exactly.
- **Grind cue:** "sea-salt grind" gives a visual size anyone can match without a grinder dial number; coarse particles extract slowly and evenly over a long steep.
- **Steep time:** 16 hours at room temperature sits in the center of the 12–18h window — full extraction and sweetness without the woody bitterness of an over-long steep, and room temperature is more repeatable than fridge temperature, which varies by shelf.
- **Filtering:** filtering twice removes fines that keep extracting in the bottle; not squeezing the filter keeps bitter, astringent liquid from the grounds out of the concentrate.
- **Dilution:** 1:1 with water or milk lands at drinking strength with no measuring ambiguity.
- **Pro secret:** a pinch of salt suppresses bitterness perception at the taste-receptor level (sodium effect) below the threshold where the coffee tastes salty, rounding the cup without sugar.

To scale, keep the 1:7 ratio: 50g coffee + 350g water for a half batch, or 200g + 1400g for a double batch in a bigger jar; steep time and 1:1 dilution stay the same.

## Run

```bash
python3 main.py
```

Writes the recipe to `/output/entry.txt` if `/output` exists and is writable, otherwise to `entry.txt` beside the script, sets mode 0644, and prints the path, the recipe, and its character count.

Keep the finished concentrate sealed in the fridge and use it within about a week; dilute only what you are about to drink so the rest stays at full strength.
