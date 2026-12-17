#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card: writes /output/entry.txt.

One structured card (600-950 characters, hard cap 1000) for a real
late-night dish built entirely from cupboard staples.
"""
import os

CARD_LINES = [
    "2 A.M. PANTRY RESCUE: GARLIC-CHILI PEANUT NOODLES",
    "Serves 1 in 10 minutes; nothing fresh needed.",
    "",
    "INGREDIENTS (all cupboard):",
    "- 100 g spaghetti or 1 pack instant noodles",
    "- Sauce 4:2:2:1: 2 tbsp peanut butter, 1 tbsp soy,",
    "  1 tbsp vinegar/lime, 1.5 tsp sugar",
    "- 1 tsp oil, 1 grated garlic clove, 1/2 tsp chili",
    "  flakes, pinch of salt; optional egg/peas/tuna",
]

CARD_LINES += [
    "",
    "METHOD:",
    "1. Boil noodles 1 minute shy of packet time. Save",
    "   120 ml starchy water, then drain.",
    "2. Whisk sauce ingredients in your eating bowl.",
    "3. Sizzle garlic + chili in oil on low, 20 seconds:",
    "   fragrant, never brown.",
    "4. Pour hot oil over sauce; whisk in 80 ml noodle",
    "   water to a pourable cream.",
    "5. Toss noodles 30 seconds (add peas/tuna, or top",
    "   with a fried egg). Too thick? Last 40 ml water.",
    "   Taste: salty, sour, then warm.",
    "",
    "PRO TIP: Starchy water emulsifies peanut butter so",
    "it clings instead of clumping — never tap water.",
    "Sauce in the serving bowl: one pan, one bowl.",
]


def main():
    text = "\n".join(CARD_LINES) + "\n"
    assert 600 <= len(text) <= 950, f"card is {len(text)} chars"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
