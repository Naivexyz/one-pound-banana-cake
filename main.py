#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes the recipe to /output/entry.txt.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 1000 characters,
not only white space. The program is pure standard library and fully
deterministic: it writes the same bytes on every run, so the grader's
two runs produce identical output.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: flour, butter, sugar, eggs (~8 shelled), very ripe bananas; plus 2 tsp baking powder, 1 tsp soda, 1 tsp vanilla, pinch of salt.

1. Oven 180C (160C fan/350F). Butter and line a 23 cm tin.
2. Mash bananas, a few lumps left.
3. Cream butter and sugar 4 min until pale; add eggs one at a time, then vanilla, banana.
4. Fold in flour, baking powder, soda, salt in 2 goes; stop when flour disappears.
5. Bake 55-60 min until deep gold; a skewer shows moist crumbs, not batter. Cool 10 min, then rack.

Warm, it smells of toffee and banana; dense, damp, springy crumb, caramel banana.

VARIATIONS
- Chocolate: 60 g flour becomes cocoa; fold in 100 g dark chips.
- Spiced crumb: 1 tsp cinnamon, 1/2 tsp nutmeg, and a 60 g brown sugar + 40 g butter topping.

TIPS
- Moist crumb: black-skinned bananas only; under-ripe bakes dry.
- Even rise: weigh the eggs; over-mixing tunnels and sinks it.
- Banana flavour: mash, don't blend; lumps caramelise and keep it loud.
"""

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    text = RECIPE.strip() + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    n = len(text)
    print(f"wrote {path}: {n} characters")
    assert 1 <= n <= 1000, f"entry is {n} characters, gate is 1-1000"
    assert text.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()
