# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Buruhcrypto777/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Buruhcrypto777/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in prompt formula that turns any small product into a
studio-quality e-commerce photo, plus one filled example. The whole
entry is under 120 words, so a seller can paste it into an image tool
today.

## The idea

Most product-photo prompts say "studio lighting, white background"
and leave every decision that actually determines the shot to chance.
This formula locks those decisions into the template itself:

- **Composition** — dead-center, filling 80% of the frame with even
  margins: large enough to read at thumbnail size, never cropped.
- **Background** — a seamless sweep in a chosen tone, no horizon line.
- **Camera** — eye-level, 85mm lens (no wide-angle bulge on small
  products), f/8 so the whole object is tack-sharp.
- **Lighting in three parts** — a large softbox at 45° left for soft
  directional modelling, a weaker fill from the right to lift shadows
  without erasing them, and a rim light behind so the product's edge
  separates from the backdrop.
- **Contact shadow** — a soft shadow directly beneath the product, so
  it sits on the surface instead of floating.
- **Colour and style** — true-to-life colour with no cast (a shifted
  colour means returns), clean minimalist style, square crop for
  marketplace listings.
- **Negatives** — no hands, props, text, logos, reflections, glare,
  or blur: the things image models most often invent.

Only three placeholders change between products — `[PRODUCT]`,
`[COLOR/FINISH]`, and `[BACKDROP TONE]` — so a new product drops in
with a word or two swapped and nothing else rewritten. The filled
example resolves every slot for an amber glass serum dropper bottle
with a matte black cap on a warm-ivory sweep: a scene any studio
could actually shoot.

## Running it

```sh
python3 main.py
```

Writes the entry text to `$OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), UTF-8 with a trailing newline. Pure standard
library, no dependencies, deterministic output.

---

Built for the make.fun bounty above. New to make.fun? Join here:
https://make.fun/r/1dmvtzwc
