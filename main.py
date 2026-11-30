#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe
(tangzhong method) to /output/entry.txt.

The tangzhong (cooked milk-flour roux) is the signature technique: it
pre-gelatinises part of the flour so a strong, high-protein dough stays
soft for days instead of turning tough. Its flour and milk are subtracted
from the main dough so the totals still add up to exactly 1 kg flour and
550 ml milk.
"""

import os

ENTRY = """TANGZHONG DONUTS (1 kg high-protein flour)

Tangzhong: whisk 100 g flour into 250 ml milk; cook on low to 65 °C. Cool 15 min.
Dough: 900 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, 2 eggs (100 g), 300 ml lukewarm milk, 80 g butter, plus the tangzhong. Totals: 1 kg flour, 550 ml milk.
Knead 12 min until smooth and elastic; rest 10 min, then knead in the butter.
Proof 60–90 min until doubled. Roll 1.5 cm thick, cut 8 cm rings (about 24 donuts), proof 30 min more.
Fry at 170–175 °C, 2 min per side, until golden; drain on a rack.
1 — Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts.
2 — Chocolate-coffee glaze: melt 100 g dark chocolate, 2 tbsp cream, 1 tsp instant coffee; dip, sprinkle sea salt.
Tips: 1) Greasy? Oil below 170 °C — use a thermometer, fry 3–4 at a time. 2) Flat? Milk over 40 °C kills yeast — keep it lukewarm, add salt last. 3) Stale? Tangzhong keeps them soft 2 days airtight; never refrigerate — reheat 10 sec."""


MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text: str) -> None:
    """Enforce the competition gate: 1-1000 characters, not only whitespace."""
    if not text.strip():
        raise SystemExit("error: entry is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"error: entry is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
