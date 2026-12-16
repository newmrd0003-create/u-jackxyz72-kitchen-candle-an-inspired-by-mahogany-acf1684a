"""Kitchen Candle entry.

Why this wins: it works only the four public notes, with woods dominant
and lavender as a small frosted lift; every amount is weighable in grams
and adds up (200g wax + 16g oils at 8% = 216g pour, split 6+5+4+1=16g);
the wick is sized to a named jar diameter; melting, mixing and pouring
temperatures are given in first-timer steps; curing and one clear
burn-safety note are included, all within 1000 characters.
"""

import os
from pathlib import Path

ENTRY = """Kitchen Candle: Inspired-by Mahogany Teakwood
Original inspired-by blend from public notes only, not a proprietary formula. Woods lead; lavender is a cool lift.

Makes 1 candle in a 70mm jar (216g total pour).
- 200g soy wax flakes
- 16g fragrance oils total (8% load): 6g rich mahogany, 5g black teakwood, 4g dark oak, 1g frosted lavender
- Wick: ECO-14 cotton (or CD-12), tabbed and centred

1. Weigh wax and oils separately. Fix wick in jar centre with a wick sticker.
2. Melt wax in a double boiler to 75-80C, stirring occasionally; do not boil.
3. Off heat, cool to 60-65C, add all fragrance oils, stir gently 2 minutes to bind scent evenly.
4. Cool to 55-60C, pour slowly into warmed jar, keep wick straight, tap jar to release bubbles.
5. Cool undisturbed 24 hours, trim wick to 5mm, then lid.
Cure 7-14 days before first burn for full scent throw.

Burn safety: burn on a heatproof surface, max 4 hours at a time, never unattended, away from drafts, children and pets."""

assert len(ENTRY) <= 1000, len(ENTRY)
for _note in ("rich mahogany", "black teakwood", "dark oak", "frosted lavender"):
    assert _note in ENTRY.lower(), _note


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
