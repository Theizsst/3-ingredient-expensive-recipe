"""One-line entry: a 3-ingredient home recipe that tastes expensive.

The trick is patience in a dry pan. Mushrooms seared untouched give up
their water and brown deeply instead of steaming, so butter and garlic
added at the very end taste like a steakhouse side, not a home fry-up.
"""

from pathlib import Path

INGREDIENTS = ("mushrooms", "butter", "garlic")

RECIPE = (
    "Sear 300g mushrooms untouched in a dry pan 4 minutes until deep gold, "
    "then toss in foaming butter with 2 grated garlic cloves: "
    "glossy, nutty, steakhouse-rich."
)


def check(recipe: str) -> None:
    """Fail loudly if the line ever breaks the competition gate."""
    if not 1 <= len(recipe) <= 160:
        raise ValueError(f"recipe is {len(recipe)} characters, gate is 1-160")
    if "\n" in recipe or recipe != recipe.strip():
        raise ValueError("recipe must be exactly one trimmed line")
    lowered = recipe.lower()
    for ingredient in INGREDIENTS:
        if ingredient not in lowered:
            raise ValueError(f"missing ingredient: {ingredient}")
    if len(INGREDIENTS) != 3:
        raise ValueError("the recipe must name exactly three ingredients")


def main() -> None:
    check(RECIPE)
    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path("out")
        out_dir.mkdir(exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    print(f"{len(RECIPE)} characters written to {target}")
    print(RECIPE)


if __name__ == "__main__":
    main()
