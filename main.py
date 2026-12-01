"""Donut Duel: The 1 kg High-Protein Recipe entry for make.fun.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The recipe is stored in entry.txt next to this file
and copied verbatim, so two runs produce byte-identical output.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the recipe if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 1000 characters, not only whitespace.
    The check runs on every invocation, so a bad entry.txt fails loudly
    instead of submitting a bad recipe. The recipe must stay complete
    but compact: exact amounts, timed steps, two glazes and three tips
    all have to fit, so every word earns its place and nothing is
    repeated. A recipe that a judge cannot actually cook from is just
    a shopping list, so the steps carry their own times and temperatures.
    """
    recipe = text.strip()
    if not recipe:
        raise ValueError("entry must not be blank")
    if len(recipe) > 1000:
        raise ValueError(f"entry is {len(recipe)} chars, over the 1000 limit")
    return recipe


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
