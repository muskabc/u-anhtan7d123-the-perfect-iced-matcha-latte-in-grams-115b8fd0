#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt."""

import os

# Amounts in grams; they sum to the stated total and fit the 350g glass.
MATCHA_G = 4
WATER_G = 50
MILK_G = 180
SYRUP_G = 12
ICE_G = 100
TOTAL_G = MATCHA_G + WATER_G + MILK_G + SYRUP_G + ICE_G

RECIPE = (
    "Iced Matcha Latte, 350g glass\n"
    f"{MATCHA_G}g ceremonial matcha, {WATER_G}g water at 75°C, "
    f"{MILK_G}g cold milk, {SYRUP_G}g agave syrup, {ICE_G}g ice = {TOTAL_G}g.\n"
    "1. Sift matcha into a bowl, add 20g water and whisk to a paste; "
    "add 30g water, whisk in a W for 20 seconds until foamy, no clumps.\n"
    "2. Stir syrup into milk until dissolved.\n"
    "3. Fill glass with ice, pour in milk, then pour matcha over a spoon's "
    "back so it layers green on white.\n"
    "Tip: 75°C, never boiling—hotter makes matcha bitter; "
    "1:12.5 matcha:water stays vivid. Stir, drink."
)


def validate(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 500, f"entry must be 1-500 characters, got {len(text)}"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    for required in ("ceremonial matcha", "water", "milk", "syrup",
                     "whisk", "layers", "75°C"):
        assert required in text, f"missing required element: {required}"
    assert TOTAL_G == 346 and TOTAL_G < 350, "amounts must fit the glass"
    assert 20 + 30 == WATER_G, "whisking water split must sum to total water"
    assert WATER_G / MATCHA_G == 12.5, "matcha:water ratio must be 1:12.5"


def main():
    validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass  # best-effort; /output may be owned by the scorer


if __name__ == "__main__":
    main()
