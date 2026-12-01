"""Write the upgraded instant-noodle recipe to /output/entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR (default /output),
writes the recipe exactly as written, nothing else. Stdlib only, no
network, no clock, deterministic.
"""

import os

# Why this recipe (judge criteria, competition.yaml):
# 1. One pack, exact amounts (500 ml water, 80 g pork, timed steps) — nothing vague.
# 2. Delicious: miso depth + peanut richness + black-vinegar acid + chilli heat,
#    layered so the noodles still taste of themselves.
# 3. Inventive: miso-peanut tan-tan broth, beyond the usual cheese slice and soy sauce.
# 4. Beginner-proof: numbered steps, times, heat levels, one pot.
# 5. Two concrete variations and three tips, all aimed at a rich bowl that stays firm.
RECIPE = (
    "One pack, upgraded: Miso-Peanut Tan-Tan Bowl. Broth: 1 pack noodles + "
    "sachet, 500 ml water, 1 tbsp white miso, 1 tbsp smooth peanut butter, "
    "1 tsp chilli crisp, 1 tsp black vinegar, 1 tsp sesame oil. Protein: "
    "80 g thin-sliced pork (or firm tofu). Veg: 2 spring onions; 1 small "
    "carrot, matchsticked. Egg: 1, jammy. Toppings: 1 tsp toasted sesame "
    "seeds. Steps: 1. Boil 500 ml water; add the egg, 6 min 30 sec, ice "
    "bath 2 min, peel, halve. 2. Same pot, high heat: stir-fry pork 90 sec, "
    "remove. 3. Add noodles + sachet, cook 3 min, medium heat. 4. Off heat, "
    "whisk in miso, peanut butter, vinegar, sesame oil. 5. Serve: noodles, "
    "broth, pork, carrot, egg, spring onions, sesame, chilli crisp. "
    "Variations: 100 g mushrooms fried 3 min instead of pork; 1 tbsp "
    "tahini + 1 tsp honey instead of peanut butter. Tips: 1. Cook noodles "
    "30 sec under packet time; they finish in the hot broth. 2. Whisk miso "
    "and peanut butter off the heat or they split. 3. Eat at once; vinegar "
    "keeps the broth bright, noodles firm."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-1000
    # characters, not only white space. Fail loudly here rather than
    # shipping an entry the gate would refuse.
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert "\n" not in RECIPE and RECIPE.strip(), "recipe must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
