"""Midnight Espresso Vanilla: a 30 g inspired-by perfume recipe.

Coffee is weighed above vanilla on purpose.  That ratio keeps the
gourmand centre bitter and dark, while pear and pink pepper brighten
the opening and patchouli with cedar dry down the base.
"""

from pathlib import Path


# (ingredient, grams) -- aromatics total 5.00 g in 25.00 g alcohol,
# a 16.7% fragrance concentration for a small eau de parfum batch.
FORMULA = (
    ("96% perfumer's alcohol", 25.00),
    ("black coffee absolute", 1.50),
    ("vanilla absolute", 1.20),
    ("jasmine absolute", 0.60),
    ("orange blossom absolute", 0.45),
    ("patchouli oil", 0.40),
    ("pear accord", 0.30),
    ("cedarwood oil", 0.30),
    ("pink pepper oil", 0.25),
)

BALANCE = (
    "Coffee outweighs vanilla: bitter and dark, not milky cafe "
    "sweetness. Pear/pink pepper sparkle first, jasmine/orange "
    "blossom lift the heart, patchouli/cedar give a dry woody base."
)
METHOD = (
    "Mix in glass: coffee, vanilla, patchouli, cedar + half the "
    "alcohol; cap, swirl (warm-water bath if thick). Add florals, "
    "pear, pink pepper, then rest of alcohol; shake 1 minute."
)
AGEING = (
    "Seal, macerate cool/dark 3 weeks, shake daily in week 1. "
    "Chill 24h, paper-filter if cloudy, cure 1 week more. "
    "At 16.7% fragrance it wears close, lasting through the evening."
)
SAFETY = (
    "Patch test: 1 drop inside elbow, wait 48h; stop if irritation. "
    "External use only, flammable; avoid eyes/broken skin; follow "
    "supplier allergen/IFRA limits."
)


def recipe_text() -> str:
    weighed = "; ".join(f"{name} {grams:.2f}g" for name, grams in FORMULA)
    lines = [
        "Midnight Espresso Vanilla (30g, inspired by Black Opium notes)",
        f"Weigh: {weighed}.",
        BALANCE,
        METHOD,
        AGEING,
        SAFETY,
    ]
    return "\n".join(lines)


def main() -> None:
    if round(sum(grams for _, grams in FORMULA), 2) != 30.00:
        raise ValueError("formula must total exactly 30.00g")
    text = recipe_text()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe length {len(text)} is outside 1-1000")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
