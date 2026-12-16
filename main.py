import os

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle (my original blend from public notes, not the proprietary formula)

Makes one 300 ml heatproof jar (75 mm inside diameter), 216 g total fill.
You need: 0.1 g scale, thermometer, 200 g coconut-soy wax, 16 g candle fragrance oils — rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g (8% of wax weight; woods lead, lavender is the cool top note), CD-18 cotton wick, wick sticker.

1. Fix wick at jar centre with sticker; hold upright with a peg across rim.
2. Melt wax in double boiler to ~80°C, stirring; never use direct flame.
3. Off heat at ~80°C, add fragrance oils; stir gently 2 minutes to bind.
4. Cool to 57-60°C, pour slowly leaving ~1 cm headspace; re-centre wick. Cool undisturbed 24 hours, then lid.
5. Cure 10-14 days for scent throw. Trim wick to 5 mm before each burn; test-burn to check CD-18 suits your jar.

Safety: burn on heatproof surface away from flammables; never leave unattended; max 4 hours at a time."""


def validate(text):
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def main():
    text = validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
