#!/usr/bin/env python3
"""Kitchen Perfumery entry: writes one inspired-by perfume recipe.

The recipe uses only the seven public notes (lemon, grapefruit, mint,
ginger, cedarwood, sandalwood, incense), in gram weights that sum to a
30.00 g batch at 15% fragrance oils in perfumer's alcohol. It is an
original home blend inspired by a blue citrus-wood style; it does not
claim to be, or to reproduce, any branded perfume.
"""

import os
from pathlib import Path

ENTRY = """Blue Kitchen, inspired-by (not the original) - 30.00g, 15% perfume
Top: lemon 0.70g, mint 0.20g
Heart: grapefruit 1.00g, ginger 0.60g
Base: cedarwood 0.90g, sandalwood 0.70g, incense 0.40g
96% perfumer's alcohol: 25.50g (oils 4.50g; total 30.00g)
Mix: Put a clean glass bottle on a 0.01g scale and tare it. Add sandalwood, cedarwood, incense and ginger, swirling after each, then grapefruit, lemon and mint. Pour in the alcohol slowly, cap, label with the date and shake 30 seconds.
Macerate: Keep capped in a cool, dark cupboard 14 days, shaking gently daily for the first week. Rest 2 days, then spray: bright citrus-mint first, warm ginger and woods later.
Patch test: Dab one drop on your inner forearm, wait 24 hours, and do not use it if you get redness or itching."""

# Gram check: oils 0.70+0.20+1.00+0.60+0.90+0.70+0.40 = 4.50 g,
# plus 25.50 g alcohol = 30.00 g total, i.e. 15% fragrance.
# Pyramid: top 0.90 g (lemon, mint), heart 1.60 g (grapefruit,
# ginger), base 2.00 g (cedarwood, sandalwood, incense) - the base
# is deliberately the heaviest layer so the citrus opening is anchored.
OILS_G = [0.70, 0.20, 1.00, 0.60, 0.90, 0.70, 0.40]
ALCOHOL_G = 25.50
assert abs(sum(OILS_G) - 4.50) < 1e-9
assert abs(sum(OILS_G) + ALCOHOL_G - 30.00) < 1e-9

# Only the seven public notes may appear in the recipe.
PUBLIC_NOTES = [
    "lemon", "grapefruit", "mint", "ginger",
    "cedarwood", "sandalwood", "incense",
]
assert all(note in ENTRY for note in PUBLIC_NOTES)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    if not 1 <= len(written) <= 800:
        raise SystemExit(f"gate failed: {len(written)} chars (need 1-800)")
    if not written.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if written != ENTRY:
        raise SystemExit("verification failed: file does not match entry")
    print(f"entry written ({len(written)} chars) to {out_path}")


if __name__ == "__main__":
    main()
