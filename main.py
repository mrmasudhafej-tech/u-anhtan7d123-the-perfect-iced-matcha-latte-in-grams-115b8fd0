#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams: one short recipe, weighed."""
import os

RECIPE = (
    "Whisk 4g ceremonial matcha with 40g water at 75C in a W motion for "
    "20 seconds until glossy and foamy, no lumps. Fill a glass with 120g "
    "ice, pour in 180g cold milk and 12g honey syrup, then float the "
    "matcha slowly over the back of a spoon so it layers green on white. "
    "Tip: water hotter than 80C scorches matcha bitter; 75C keeps it "
    "sweet, and whisking at 1:10 matcha-to-water makes it pour like silk. "
    "Stir once, drink cold."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
