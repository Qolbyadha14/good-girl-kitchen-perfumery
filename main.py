#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe -- make.fun entry.

Deterministic, stdlib only: no network, no random, no clock,
no model call. Writes one inspired-by perfume recipe (at most
1000 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting
to /output/entry.txt.

Design: a 20.0g first batch at 15% oils (3.0g oils + 17.0g
perfumer's alcohol), using only the public Good Girl notes --
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao,
vanilla. The base is heaviest because the scent dries down
sweet and warm; tuberose leads the heart; almond and coffee
open. Every amount is a 0.1g multiple a kitchen scale can
weigh, and the layers sum exactly (top 0.7g, heart 1.0g,
base 1.3g, oils 3.0g, batch 20.0g). Original inspired-by
blend, not the proprietary formula.
"""

import os
import sys

ENTRY = (
    "Good Girl-inspired kitchen blend, 20.0g first batch (original, not the "
    "formula; fragrance oils/accords only, not food flavouring): Top: "
    "almond 0.4g, coffee 0.3g. Heart: tuberose 0.6g, jasmine sambac 0.4g. "
    "Base: tonka bean 0.5g, cacao 0.3g, vanilla 0.5g. Add perfumer's "
    "alcohol 17.0g (3.0g oils, 15%). The base carries the most weight "
    "because Good Girl dries down sweet and warm, while tuberose leads the "
    "heart so the flowers stay bright over the coffee. 1) Tare an amber "
    "spray bottle on a 0.1g scale and add the alcohol. 2) Weigh in base, "
    "then heart, then top, swirling after each layer so nothing clumps. "
    "3) Cap, shake gently 30 seconds, label and date it. 4) Cure 14 days "
    "in a dark cupboard, shaking daily week one, until the "
    "coffee edge softens into tuberose over warm tonka-vanilla. 5) If "
    "cloudy, coffee-filter it and rest 2 more days. Keep away from flame. "
    "Patch test first: dab inside one elbow, wait 24 hours, and skip it "
    "if skin itches or reddens -- good girls test before they spray."
)

# (note, grams) per layer; only the public Good Girl notes.
LAYERS = {
    "top": [("almond", 0.4), ("coffee", 0.3)],
    "heart": [("tuberose", 0.6), ("jasmine sambac", 0.4)],
    "base": [("tonka bean", 0.5), ("cacao", 0.3), ("vanilla", 0.5)],
}
ALCOHOL_G = 17.0
BATCH_G = 20.0
MAX_CHARS = 1000


def validate(entry):
    """Fail loudly if the entry would miss the gate or criteria."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over {MAX_CHARS}")
    entry.encode("utf-8")  # gate requires UTF-8 text

    oils = 0.0
    for layer, notes in LAYERS.items():
        for note, grams in notes:
            if f"{note} {grams:.1f}g" not in entry:
                raise ValueError(f"missing {note} {grams:.1f}g in entry")
            if round(grams * 10) != grams * 10:
                raise ValueError(f"{note} {grams}g is not 0.1g-weighable")
            oils += grams
    if round(oils, 1) != 3.0:
        raise ValueError(f"oils sum to {oils}g, not 3.0g")
    if round(oils + ALCOHOL_G, 1) != BATCH_G:
        raise ValueError("oils + alcohol do not sum to the batch")
    if round(oils / BATCH_G * 100) != 15:
        raise ValueError("oil concentration is not 15%")

    # Layer order, numbered steps, curing time, patch test last.
    order = ["Top:", "Heart:", "Base:", "1)", "2)", "3)", "4)",
             "Cure 14 days", "5)", "Patch test"]
    positions = [entry.index(marker) for marker in order]
    if positions != sorted(positions):
        raise ValueError("layers/steps/cure/patch test out of order")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote {out_path}: {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
