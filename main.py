"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Writes one beginner DIY perfume recipe to /output/entry.txt. The judge
weighs accuracy to Black Opium's public notes first (black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar),
then sensible grams for a small batch, then safe beginner steps with
maceration, curing and a patch test, then clarity. The recipe is laid
out as top, heart and base so the note pyramid reads at a glance, every
ingredient is a real perfumery material weighed in grams, the amounts
sum to a 25.0g batch at about 14% fragrance, and the whole text stays
under the 1000-character gate. Deterministic, no network, no input.
Run: python3 -P -s main.py
"""

import os
from pathlib import Path

ENTRY = """Midnight Coffee Vanilla, inspired by Black Opium's public notes (not a copy): 25g batch for a 30ml spray.
Weigh on a 0.1g scale:
Perfumer's alcohol (190-proof/SDA 40B) 21.4g
Top: ethyl 2,4-decadienoate (pear, 10% in DPG) 0.3g, pink pepper oil 0.2g
Heart: black coffee CO2 extract 0.5g, jasmine absolute 0.4g, orange blossom absolute 0.3g
Base: vanillin 0.7g, vanilla absolute 0.3g, patchouli oil 0.4g, cedarwood oil 0.5g
Total 25.0g, about 14% fragrance (eau de parfum).
Mix: 1) Swirl vanillin in alcohol until dissolved. 2) Add base, then heart, then top, shaking 30 seconds after each. 3) Macerate capped, dark and cool, 14 days, shaking gently daily in week one; cure undisturbed 7 more days. 4) Filter through a coffee filter if sediment remains, then bottle.
Safety: wear gloves for concentrates; flammable, keep from flames, eyes and children; never ingest. Patch-test one spray inside the elbow, wait 24 hours, stop if red or itchy. Check suppliers' skin/IFRA limits first."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    # Guard the judging criteria in code: all eight public notes named,
    # and the weighed grams really sum to the stated 25.0g batch.
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in text.lower(), f"missing note: {note}"
    grams = (21.4, 0.3, 0.2, 0.5, 0.4, 0.3, 0.7, 0.3, 0.4, 0.5)
    assert abs(sum(grams) - 25.0) < 1e-9, f"grams sum to {sum(grams)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(text, encoding="utf-8")
    out_file.chmod(0o644)  # grader reads outputs as another user


if __name__ == "__main__":
    main()
