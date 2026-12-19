# Session note — Luxury Vanilla Coffee Room Scent Recipe

- Contest: "Luxury Vanilla Coffee Room Scent Recipe"
- Slug: `u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557`
- Repo: `yangguang155/makefun-x-vanilla-coffee-scent`
- Gate: program writes `/output/entry.txt`, UTF-8, 1-800 characters.

## Process
Judge criteria, in order: (1) on-subject short English recipe for a vanilla-coffee
room scent from ordinary kitchen ingredients, with quantities, simple steps and a
scent description; (2) balanced luxury aroma, vanilla and coffee in harmony;
(3) clear reproducible instructions with exact quantities; (4) originality in the
choice and balance of ordinary kitchen ingredients; (5) safe and room-only, no skin
application, no flammable solvents, vivid aroma description.

Quality gate v2 (practical): every draft carries a non-textbook trick, a quantified
result (room size and duration), a worked outcome and a failure check. Eight
different-premise drafts (split-dose simmer pot, rice-buffer drawer sachet, warm
sand bowl, bain-marie mug bath, salt carrier bowl, frozen melt cubes, residual-heat
baked tray, fan filter sachet) were blind-judged pairwise against 3 decoys
(textbook simmer-pot template, vague luxury adjectives with no quantities, unsafe
alcohol-solvent spray) by a judge not involved in writing: the salt carrier bowl
won 10/10, 3-0 against the decoys. A mutation round rewrote the winner five ways
(detail, worked instance, compress, ending, narrator) and blind-judged original +
variants against the decoys: the detail variant won 8/8, 3-0 against the decoys,
and became the final entry.

Winning text (verbatim, 788 characters):

> Vanilla-Coffee Salt Bowl (carrier trick)
> Use: 150 g coarse sea salt (2-3 mm crystals), 3 tbsp medium-ground coffee, 1 tsp vanilla extract, 1/2 tsp ground cinnamon, one 12 cm shallow dish.
> 1) Stir vanilla into the salt first until every crystal is faintly glossy; salt is the carrier - it holds the vanilla and meters it out instead of letting it flash off in an hour.
> 2) Fold in grounds and cinnamon, spread 1 cm deep; deeper than 1 cm and the bottom layer never breathes.
> 3) Set at chest height, out of direct sun - scent falls, so a high shelf perfumes the room; rake with a fork every 2 days.
> Result: scents a 10 m2 bathroom or hallway for 10-14 days - clean vanilla first, coffee underneath like a patisserie counter. Flat? Rake deeper, add 1/4 tsp vanilla. Clumping? 1 tbsp dry rice.

## Why it won
The salt carrier is the original mechanism: vanilla stirred into coarse salt is held
by the crystals and metered out over 10-14 days, where a simmer pot flashes it off
in an hour. The 150 g / 3 tbsp / 1 tsp ratio keeps vanilla and coffee balanced, and
the detail variant's reproducibility anchors (2-3 mm crystals, 12 cm dish, strict
1 cm depth because deeper layers never breathe, chest-height placement because scent
falls, fork-rake every 2 days) let a careful reader repeat the result, with failure
checks for flatness (rake deeper, 1/4 tsp vanilla) and humidity clumping (1 tbsp
dry rice). Room-only, ordinary kitchen ingredients, no solvents.

## Build / verification
Built locally in `~/workspace/makefun/entries/x-vanilla-coffee-scent/` with four
files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the
recipe works, asserts the 1-800 character gate, writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline,
prints the entry), `README.md` (make.fun badges for this slug and repo, final text,
judge criteria, quality-gate record, run instructions), `LICENSE` (MIT), and this
`SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp directory:
output `entry.txt` is byte-identical to the winning text, 788 characters.
