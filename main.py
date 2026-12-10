#!/usr/bin/env python3
"""Write an original, inspired-by home fragrance recipe (not the official formula)."""
import os
from pathlib import Path

RECIPE = """540 AT HOME — inspired-by, not the official formula. 30 ml at 20%.
Buy pre-diluted (perfumery supplier); pipette into glass.

CONCENTRATE (6.0 ml): ambroxan 10% in DPG 1.8 (ambergris); Hedione 1.2 (jasmine lift); Iso E Super 0.9 (amberwood); ethyl maltol 10% 0.6 (sugar cane); jasmine sambac absolute 10% 0.45; safraleine 10% 0.30 (saffron); Atlas cedar oil 0.30; fir balsam absolute 10% 0.30; low-atranol oakmoss 10% 0.15.

METHOD: 1) Add oakmoss, fir, cedar, ethyl maltol, ambroxan, Iso E Super, Hedione, jasmine, safraleine last. Swirl; rest sealed 48h. 2) In a 30 ml spray bottle, concentrate + 24 ml perfumer's alcohol (or 190-proof ethanol); shake 30s. 3) Macerate 14 days cool/dark, shaking daily week one; sparkle settles into warm amber, rounder by week three.

WEAR: two sprays max — it projects. Patch-test inside elbow 24 hours; never on broken skin; check supplier IFRA limits before scaling. Flammable: keep from flame, eyes, children. Store upright, dark, cool; use within a year.
"""

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == text

if __name__ == "__main__":
    main()
