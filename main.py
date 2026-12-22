#!/usr/bin/env python3
"""make.fun entrypoint: writes a DIY perfume recipe to /output/entry.txt.

Program/v1 competition entry for "Kitchen Perfumery: An Inspired-by J'adore
Recipe". Runs with no network and no secrets; everything it needs ships here.
"""
import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


RECIPE = """Golden Orchard Eau de Parfum — an original inspired-by blend from J'adore's public notes (not its formula), one small bottle.

Base: 2 g vanilla, 1 g cedarwood, 2 drops blackberry, 1 g musk accord.
Heart: 3 drops jasmine, 2 drops rose, 2 drops lily-of-the-valley, 1 drop each of tuberose, freesia, orchid, plum and violet.
Top: 3 drops pear, 2 drops melon, 2 drops mandarin, 2 drops bergamot, 1 drop peach, 1 drop magnolia.
Dilute with 8 g perfumer's alcohol (or vodka).

Mixing order: stir the base oils together first. Then whisk in the heart notes. Finish with the top notes, funnel into the bottle, top up with alcohol, close and shake.

Macerate two weeks in a cool, dark cupboard, shaking once a day.

Patch test: dab a little on your inner arm, wait 24 hours, and do not use if redness or itching appears.
"""

REQUIRED_NOTES = (
    # top
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    # heart
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet",
    # base
    "musk", "vanilla", "cedar", "blackberry",
)


def main():
    text = RECIPE.strip()
    assert 1 <= len(text) <= 900, f"deliverable must be 1-900 chars, got {len(text)}"
    assert text.strip(), "deliverable must not be only whitespace"
    missing = [n for n in REQUIRED_NOTES if n not in text.lower()]
    assert not missing, f"recipe is missing named notes: {missing}"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} bytes to {path}")


if __name__ == "__main__":
    main()
    sys.exit(0)
