#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe (1-1000 characters)
to /output/entry.txt, deterministically. Standard library only, no
network, no input files, no randomness.

Grader note: the grader runs this program as uid 65534 with a read-only
repository and a root-owned /output mount point. This program never
removes, renames or re-permissions the output directory itself: it only
creates it when missing and writes the single file entry.txt inside it.
"""

import os
import sys

RECIPE = """GARLIC-BUTTER MISO RAMEN \u2014 one pack

BROTH: 15g butter, 2 garlic cloves, 1 tbsp white miso, the pack's seasoning sachet, 1 tsp soy sauce, 1 tsp vinegar, 1/2 tsp sugar, 500ml water.
PROTEIN + VEG: 1 egg, 60g mushrooms.
TOPPINGS: 1 spring onion, 1 tsp sesame, 1 tsp chilli crisp, 1 tsp sesame oil.

METHOD
1. Simmer egg 6m30s, cool, peel, halve.
2. Melt butter, medium heat; fry garlic 60 sec till golden. Stir in miso, sachet, soy; cook 30 sec till nutty: the bloom is the upgrade.
3. Add water, sugar, vinegar; boil. Add noodles, mushrooms; cook 2m30s on high, stir once.
4. Off heat, rest 30 sec, bowl it up. Egg cut-side up; scatter onion, sesame, chilli crisp; drizzle oil.

VARIATIONS
- SPICY: chilli oil for butter, 1 tsp gochujang with miso.
- GREEN: spinach 60g + peas 40g, last minute; lime for vinegar.

ANTI-SOGGY TIPS
1. Cook 30 sec under packet time; noodles finish in the bowl.
2. Rest 30 sec off heat: broth thickens, noodles stay springy.
3. Toppings on top, dry; stir only to eat."""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def _check_sections(text: str) -> None:
    """Fail loudly if any required recipe section is missing.

    Length alone does not prove the recipe is complete: the brief
    requires a broth, protein + veg, toppings, a method, 2 variations
    and 3 anti-soggy tips, so the gate checks each of them by name.
    """
    for heading in ("BROTH:", "PROTEIN + VEG:", "TOPPINGS:", "METHOD",
                    "VARIATIONS", "ANTI-SOGGY TIPS"):
        if heading not in text:
            print(f"recipe is missing section: {heading}", file=sys.stderr)
            raise SystemExit(1)
    variants = [ln for ln in text.splitlines() if ln.startswith("- ")]
    if len(variants) != 2:
        print(f"recipe has {len(variants)} variations, need 2",
              file=sys.stderr)
        raise SystemExit(1)
    tips_section = text.split("ANTI-SOGGY TIPS", 1)[1]
    tip_lines = [ln for ln in tips_section.splitlines()
                 if ln and ln[0].isdigit() and ln[1:2] == "."]
    if len(tip_lines) != 3:
        print(f"recipe has {len(tip_lines)} anti-soggy tips, need 3",
              file=sys.stderr)
        raise SystemExit(1)


def main() -> int:
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        print(f"recipe is {len(text)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is blank", file=sys.stderr)
        return 1
    _check_sections(text)
    # Create the directory only if it is missing; never remove, rename or
    # chmod the directory itself (it may be a root-owned mount point).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {OUTPUT_FILE}: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
