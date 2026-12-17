import os

TEXT = """Vanilla Coffee Simmer Pot
You need: 800 ml water, 32 g whole coffee beans, lightly crushed, 16 g vanilla sugar, 1 cinnamon stick (3 g), 6 g dried orange peel.
1. Water, cinnamon and peel go in a 1-litre pan. Bare simmer, lid ajar, 5 minutes.
2. Add beans; crushed whole beans give clean roast, not bitter grounds. Tiny bubbles, never a rolling boil, 12 minutes.
3. Stir in vanilla sugar last so its softness stays on top. Gentlest simmer 5 more minutes; top up with 100 ml hot water below half.
Bright orange and cinnamon first, then fresh roast wrapped in vanilla, like stepping into a good cafe, for about an hour. Room scent only: do not drink or put on skin. Never leave unattended or let it boil dry; discard after use.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
