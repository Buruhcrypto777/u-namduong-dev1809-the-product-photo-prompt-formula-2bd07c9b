#!/usr/bin/env python3
"""The Product Photo Prompt Formula -- a reusable fill-in prompt.

Most product-photo prompts fail because they leave the decisions that
actually determine the shot to chance: "studio lighting, white
background" tells an image model almost nothing. This entry locks
every photographic decision into the template itself, so the seller
only swaps the product, its colour/finish, and the backdrop tone --
one or two words -- and nothing else needs rewriting.

Why each locked slot earns its place:

* Composition: dead-centre, filling 80% of the frame with even
  breathing room. That is the marketplace-safe framing: large enough
  to read at thumbnail size, never cropped, never lost in empty space.
* Surface: a seamless sweep (no horizon line) in a chosen tone, so
  the background reads as one continuous studio backdrop.
* Camera: eye-level, so the product is neither looked down on nor
  heroised from below; an 85mm lens avoids the wide-angle distortion
  that bulges small products; f/8 keeps the whole object tack-sharp
  instead of a shallow-focus art shot where half the label blurs.
* Lighting, in three parts because one light is what makes amateur
  shots look flat: a large softbox at 45 degrees left gives soft,
  directional modelling; a weaker fill from the right lifts shadows
  without erasing them; a rim light behind separates the product's
  edge from the backdrop, which matters most when both are pale.
* Contact shadow: a soft shadow directly beneath the product grounds
  it on the surface. Without it, generated products float.
* Colour: true-to-life with no colour cast, because a listing photo
  that shifts the product's colour causes returns.
* Square crop: the native shape of most marketplace listings.
* Negatives: no hands, props, text, logos, reflections, glare, or
  blur -- the things image models most often invent into product
  shots, and the ones that make a listing look fake.

The filled example resolves every slot for one specific small
product -- an amber glass serum dropper bottle with a matte black
cap on a warm-ivory sweep -- a scene any studio could actually shoot,
proving the placeholders close into a real photograph rather than
only fitting in the abstract.

The whole entry (formula plus example) stays under 120 words so a
seller can paste it into an image tool as-is.
"""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT], [COLOR/FINISH], "
    "dead-center, filling 80% of frame, even margins, on a seamless "
    "[BACKDROP TONE] sweep, eye-level, 85mm lens, f/8, tack-sharp "
    "throughout. Large softbox 45\u00b0 left, weaker fill right, rim "
    "light behind for edge separation; soft contact shadow beneath, "
    "never floating. True-to-life color, no color cast, clean "
    "minimalist style, square crop. No hands, props, text, logos, "
    "reflections, glare, or blur.\n"
    "EXAMPLE: Studio e-commerce photo of an amber glass serum dropper "
    "bottle, matte black cap, dead-center, filling 80% of frame, on a "
    "seamless warm-ivory sweep, eye-level, 85mm, f/8, softbox 45\u00b0 "
    "left, fill right, rim light behind, soft contact shadow, true "
    "color, square crop, no hands, props, text, or glare."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
