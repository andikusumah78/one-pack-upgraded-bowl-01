"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded instant-noodle recipe (1-1000 chars) to
/output/entry.txt. Pure Python 3.13 stdlib, deterministic, no network.
"""

import os

TEXT = (
    "Black-Garlic Miso Butter Bowl — one pack instant noodles.\n"
    "\n"
    "Broth boost: 1 tbsp miso, 1 tsp black garlic, 1 tbsp butter, "
    "1 tsp rice vinegar, ½ tsp chilli oil, half the seasoning sachet.\n"
    "Protein: 60 g sliced chicken thigh; 1 egg, boiled 6½ minutes.\n"
    "Vegetables: 4 mushrooms, sliced; 40 g spinach; 1 spring onion.\n"
    "Toppings: 1 tsp sesame seeds; chilli oil to taste.\n"
    "\n"
    "Cook: boil 400 ml water. Add noodles; cook 2 minutes on "
    "medium-high. Add mushrooms and chicken; cook 1 minute more. Off "
    "the heat, whisk in miso, black garlic and half the seasoning, then "
    "butter until glossy. Rest 30 seconds so noodles drink the broth "
    "without going soft. Serve in a warm bowl; spinach to wilt, then "
    "egg, spring onion, sesame.\n"
    "\n"
    "Variations: (1) Tofu-peanut: 80 g fried tofu, 1 tsp peanut butter "
    "whisked in. (2) Lemon-herb: lemon zest and basil instead of black "
    "garlic.\n"
    "\n"
    "Tips: (1) Half the sachet keeps salt in check; miso and butter "
    "bring depth. (2) Resting off heat stops soggy noodles. "
    "(3) Vinegar last keeps acid bright."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text and text == text.strip(), "recipe must not be only whitespace"
    # The judge brief needs every part present: amounts for the broth
    # boost, protein, vegetables, egg and toppings, timed steps, two
    # variations and three tips — refuse to ship a recipe missing one.
    for section in (
        "Broth boost:",
        "Protein:",
        "Vegetables:",
        "Toppings:",
        "Cook:",
        "Variations:",
        "Tips:",
    ):
        assert section in text, f"recipe is missing {section}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
