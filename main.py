# Draft notes: one glass, everything weighed in grams.
# Draft notes: 4 g ceremonial matcha is vivid, not harsh.
# Draft notes: 50 g water is enough to whisk without clumps.
# Draft notes: 170 g cold milk keeps the tea flavour first.
# Draft notes: 12 g honey sweetens without hiding umami.
# Draft notes: 120 g ice chills it and slows dilution.
# Draft notes: sifting first prevents bitter green lumps.
# Draft notes: 75 C water protects sweetness; boiling scorches.
# Draft notes: a fast W whisk for 20 seconds builds foam.
# Draft notes: honey goes into milk so it dissolves evenly.
# Draft notes: milk and ice go in the glass before matcha.
# Draft notes: pouring over a spoon keeps a clean green layer.
# Draft notes: the layer is pretty, then stir before drinking.
# Draft notes: ratio 4:50:170 is the one tip to remember.
# Draft notes: no vanilla, cream or garnish; keep it simple.
# Draft notes: whole milk or oat milk both work at 170 g.
# Draft notes: gate is 1 to 500 characters of UTF-8 text.
# Draft notes: self-check guards length and required words.
import os
ENTRY = (
    "Perfect Iced Matcha Latte (1 glass)\n"
    "4 g ceremonial matcha, 50 g water, 170 g cold milk, 12 g honey, 120 g ice.\n"
    "1. Sift matcha into a bowl, add 75°C water, and whisk in a fast W motion "
    "20 seconds, until smooth and lightly foamy.\n"
    "2. Stir honey into milk. Fill a glass with ice, add milk, then slowly pour "
    "matcha over a spoon so it layers on top.\n"
    "Tip: 75°C, never boiling—hotter water turns matcha bitter; 4:50:170 "
    "stays vivid, not milky. Stir and drink."
)
def check_entry():
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    for word in ("ceremonial matcha", "water", "milk", "honey",
                 "whisk", "layers", "75°C", "4 g", "50 g", "170 g"):
        assert word in ENTRY, word
def main():
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
