"""Midnight Pantry Rescue Recipe Cards.

Writes one recipe card (600-950 characters, several lines) to
/output/entry.txt and prints it: a real late-night dish from cupboard
staples, with exact ratios, a step-by-step method and one pro tip.
Standard library only.
"""

import os

CARD = """MIDNIGHT MISO-BUTTER NOODLES (serves 1, 10 minutes)
From the cupboard: 90 g dried noodles, 1 egg, 1 tbsp miso paste, 20 g
butter, 2 tsp soy sauce, 1 tsp sugar, 1 tsp sesame oil, 1/2 tsp chilli
flakes, 1 garlic clove, 40 g frozen peas, 2 tbsp panko or crushed
crackers, 60 ml hot noodle water.
1. Boil noodles in salted water; add peas for the last 2 minutes.
   Save 60 ml cooking water, then drain.
2. Meanwhile fry panko in half the butter with garlic and chilli
   flakes, 2 minutes, until deep gold. Set aside.
3. Off the heat, whisk miso, soy, sugar, sesame oil, remaining butter
   and hot noodle water into a glossy sauce in the warm pan.
4. Return noodles and peas; toss 30 seconds until glossy. Bowl up,
   crown with a 6-minute jammy egg, halved.
5. Shower over the garlic crumbs. Eat at once, in the dark.
Pro tip: never boil miso — off the heat, its savoury, almost cheesy
depth survives instead of turning flat and salty."""


def validate(card):
    """The card must run 600-950 characters across several lines."""
    if not 600 <= len(card) <= 950:
        raise ValueError(f"card is {len(card)} characters, outside 600-950")
    if card.count("\n") < 5:
        raise ValueError("card must be laid out across several lines")
    for section in ("cupboard:", "1.", "Pro tip:"):
        if section not in card:
            raise ValueError(f"card is missing its {section!r} section")
    return card


def main():
    card = validate(CARD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(card + "\n")
    except OSError:
        pass  # stdout still carries the card if /output is unavailable
    print(card)


if __name__ == "__main__":
    main()
