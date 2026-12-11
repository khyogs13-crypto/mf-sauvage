"""Sauvage at Home: One DIY Recipe.

Writes a single original inspired-by DIY perfume recipe to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The recipe
rebuilds the Dior Sauvage scent at home from its public notes:
Calabrian bergamot on top, Sichuan pepper, lavender and star anise
in the heart, ambroxan and vanilla at the base. Deterministic:
the same text is written on every run. Python 3.13 stdlib only.
"""

import os

RECIPE = """Sauvage at Home: DIY Inspired-By Recipe (4.2 ml concentrate, makes 21 ml EDP at 20%)

TOP: Calabrian bergamot 30 drops (1.5 ml) - bright citrus opening.
HEART: lavender 18 drops (0.9 ml), Sichuan pepper 8 drops (0.4 ml), star anise 6 drops (0.3 ml) - peppered floral spice.
BASE: ambroxan 10 drops (0.5 ml), vanilla absolute 12 drops (0.6 ml) - warm amber dry-down.

1. Add base notes to a 10 ml amber glass bottle, then heart, then top; swirl gently.
2. Macerate the concentrate sealed, cool and dark, 14 days; swirl once daily.
3. Dilute: add 17 ml perfumer's alcohol (96%), shake; rest 48 hours. Final: about 21 ml at 20% - eau de parfum.
4. Chill-filter through a coffee filter if cloudy; decant into a spray bottle.

Safety: patch-test one drop on your inner arm and wait 24 h before wearing. Alcohol is flammable - no flames, mix with ventilation, keep away from eyes. Store upright, cool and dark; use within 12 months.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
