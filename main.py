"""Sauvage at Home: One DIY Recipe — make.fun entry (round 2).

Writes one fresh DIY Dior Sauvage-inspired recipe to /output/entry.txt.
Stdlib only. Respects MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR and
falls back to /input and /output.

The recipe uses a two-stage maceration (base alone first, then the full
blend), a chill-filter step, and a split-free dilution to a 20% EDP:
120 drops of concentrate (= 6 ml) plus 24 ml perfumer's alcohol = 30 ml.
"""

import os

ENTRY = (
    "DIY Sauvage \u2014 30 ml EDP at 20%. Macerate in two stages, base first. "
    "Stage one: ambroxan 10% solution 14 and vanilla absolute 26, rested alone "
    "48 hours in dark glass \u2014 the base sets its own amber before anything else "
    "touches it. Stage two: add lavender 28, Sichuan pepper 12, star anise 6, "
    "Calabrian bergamot 34 \u2014 120 drops = 6 ml in total \u2014 and rest 48 hours "
    "more, shaking daily. Chill-filter: refrigerate overnight, then strain "
    "through a coffee filter so the citrus stays glass-clear. Add 24 ml "
    "perfumer's alcohol \u2014 6 ml in 30 ml is 20% \u2014 and rest a final 24 hours. "
    "Safety: patch-test the inside of your arm for 24 hours; alcohol is "
    "flammable, keep it from flame and heat; ventilate while you mix; store in "
    "dark glass, cool and dark, standing upright. The base you made first "
    "outlives the top you added last: after eight hours only amber vanilla is "
    "left, and that is the Sauvage people remember."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
