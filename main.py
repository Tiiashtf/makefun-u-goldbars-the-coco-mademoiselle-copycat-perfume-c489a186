import os

RECIPE = """Mademoiselle at Dawn - 10 ml inspired-by spray

You need: 10 ml glass spray bottle, funnel, droppers, 7 ml perfumer's alcohol (or 190-proof vodka), 1.3 ml distilled water, a strip of orange peel.

1. Base: 3 drops patchouli, 2 vetiver, 3 vanilla, 3 white-musk fragrance oil.
2. Heart: 5 drops May rose, 4 jasmine, 3 lychee fragrance oil. Swirl.
3. Top: 6 drops sweet orange, 5 bergamot (FCF for daytime).
4. Add the alcohol and peel, cap, shake 30 seconds.
5. Rest 48 hours somewhere dark, shaking daily, then remove the peel: it lends the juicy Sicilian-orange glow no bottle quite copies.
6. Add the water, shake, rest overnight. Spray wrists and neck.

Patch-test first; keep off broken skin, away from flame. A homemade tribute - never label or sell it as the branded perfume.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
