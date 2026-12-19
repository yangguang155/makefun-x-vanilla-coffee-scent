"""make.fun entry: "Luxury Vanilla Coffee Room Scent Recipe".

The non-textbook trick is the salt carrier: vanilla is stirred into coarse
sea salt first, so every crystal holds it and meters it out over 10-14
days instead of flashing off in an hour like a simmer pot. Balance comes
from the ratio (150 g salt, 3 tbsp medium-ground coffee, 1 tsp vanilla,
1/2 tsp cinnamon) and from reproducibility details a generic recipe omits:
2-3 mm crystals, a 12 cm dish, a strict 1 cm depth (deeper and the bottom
layer never breathes), chest-height placement because scent falls, and a
fork-rake every 2 days. It quantifies the result (a 10 m2 room for
10-14 days), describes the aroma vividly (clean vanilla first, coffee
underneath like a patisserie counter), and closes with failure checks:
flat means rake deeper and add 1/4 tsp vanilla; clumping means 1 tbsp
dry rice. Room-only, ordinary kitchen ingredients, no solvents, no skin
application. That is why it won both blind rounds against decoys.
"""

import os

ENTRY = """Vanilla-Coffee Salt Bowl (carrier trick)
Use: 150 g coarse sea salt (2-3 mm crystals), 3 tbsp medium-ground coffee, 1 tsp vanilla extract, 1/2 tsp ground cinnamon, one 12 cm shallow dish.
1) Stir vanilla into the salt first until every crystal is faintly glossy; salt is the carrier - it holds the vanilla and meters it out instead of letting it flash off in an hour.
2) Fold in grounds and cinnamon, spread 1 cm deep; deeper than 1 cm and the bottom layer never breathes.
3) Set at chest height, out of direct sun - scent falls, so a high shelf perfumes the room; rake with a fork every 2 days.
Result: scents a 10 m2 bathroom or hallway for 10-14 days - clean vanilla first, coffee underneath like a patisserie counter. Flat? Rake deeper, add 1/4 tsp vanilla. Clumping? 1 tbsp dry rice."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
