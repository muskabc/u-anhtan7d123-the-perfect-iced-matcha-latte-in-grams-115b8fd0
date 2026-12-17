#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt."""

import os
from fractions import Fraction

# Every ingredient is weighed, so the drink is reproducible gram for gram.
GLASS_CAPACITY_G = 350
INGREDIENTS_G = {
    "matcha": 4,
    "water": 50,
    "milk": 180,
    "syrup": 12,
    "ice": 100,
}
# The whisking water arrives in two additions: a paste first, then the rest.
PASTE_WATER_G = 20
TOP_UP_WATER_G = INGREDIENTS_G["water"] - PASTE_WATER_G
TOTAL_G = sum(INGREDIENTS_G.values())
EXPECTED_RATIO = Fraction(25, 2)  # water per gram of matcha, i.e. 1:12.5
MAX_ENTRY_CHARS = 500

RECIPE_LINES = [
    "Iced Matcha Latte, 350g glass",
    (
        f"{INGREDIENTS_G['matcha']}g ceremonial matcha, "
        f"{INGREDIENTS_G['water']}g water at 75°C, "
        f"{INGREDIENTS_G['milk']}g cold milk, "
        f"{INGREDIENTS_G['syrup']}g agave syrup, "
        f"{INGREDIENTS_G['ice']}g ice = {TOTAL_G}g."
    ),
    (
        f"1. Sift matcha into a bowl, add {PASTE_WATER_G}g water and whisk "
        f"to a paste; add {TOP_UP_WATER_G}g water, whisk in a W for "
        "20 seconds until foamy, no clumps."
    ),
    "2. Stir syrup into milk until dissolved.",
    (
        "3. Fill glass with ice, pour in milk, then pour matcha over a "
        "spoon's back so it layers green on white."
    ),
    (
        "Tip: 75°C, never boiling—hotter makes matcha bitter; "
        "1:12.5 matcha:water stays vivid. Stir, drink."
    ),
]
RECIPE = "\n".join(RECIPE_LINES)

REQUIRED_PHRASES = (
    "ceremonial matcha",
    "water",
    "milk",
    "syrup",
    "whisk",
    "layers",
    "75°C",
)


class RecipeError(ValueError):
    """Raised when the recipe would not satisfy the entry gate."""


def validate(text):
    """Check the gate limits and the recipe's internal arithmetic."""
    if not text.strip():
        raise RecipeError("entry must not be blank")
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise RecipeError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(text)}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise RecipeError("entry is not encodable as UTF-8") from exc

    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise RecipeError(f"missing required element(s): {', '.join(missing)}")

    for name, grams in INGREDIENTS_G.items():
        if not isinstance(grams, int) or grams <= 0:
            raise RecipeError(f"{name} must be a positive whole number of grams")
    if TOTAL_G >= GLASS_CAPACITY_G:
        raise RecipeError(
            f"ingredients total {TOTAL_G}g, leaving no headroom in a "
            f"{GLASS_CAPACITY_G}g glass"
        )
    if PASTE_WATER_G + TOP_UP_WATER_G != INGREDIENTS_G["water"]:
        raise RecipeError("whisking water split must sum to total water")
    actual_ratio = Fraction(INGREDIENTS_G["water"], INGREDIENTS_G["matcha"])
    if actual_ratio != EXPECTED_RATIO:
        raise RecipeError(
            f"matcha:water ratio must be 1:12.5, got 1:{float(actual_ratio)}"
        )
    # The printed total must agree with the weighed ingredients.
    if f"= {TOTAL_G}g." not in text:
        raise RecipeError("printed total does not match ingredient sum")


OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def write_entry(text):
    """Write the entry, then read it back to prove nothing was mangled."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        written = handle.write(text)
    if written != len(text):
        raise RecipeError(f"short write: {written} of {len(text)} characters")

    with open(path, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != text:
        raise RecipeError("entry on disk differs from the validated recipe")

    try:
        os.chmod(path, 0o644)
    except OSError:
        pass  # best-effort; /output may be owned by the scorer
    return path


def main():
    validate(RECIPE)
    write_entry(RECIPE)


if __name__ == "__main__":
    main()
