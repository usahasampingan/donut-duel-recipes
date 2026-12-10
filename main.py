#!/usr/bin/env python3
"""Donut Duel entry: writes a complete donut recipe to /output/entry.txt."""

import os

ENTRY = """Brown-Butter Cinnamon-Sugar Donuts (makes 12)

Dough: 300 g plain flour, 50 g caster sugar, 7 g instant yeast, 5 g fine salt, 120 ml warm whole milk (40 C), 1 large egg, 40 g soft butter, 1 tsp vanilla extract.

Method: Whisk flour, sugar, yeast and salt in a large bowl. Add milk, egg and vanilla; knead 8 minutes until smooth and elastic. Knead in the butter, 2 minutes more. Cover and rise 60 minutes until doubled in size. Roll dough to 1 cm thick; cut 12 rings with a 7 cm cutter and a 2.5 cm hole. Rest 25 minutes on floured trays until puffy. Heat oil to 175 C. Fry in batches of 3 so the oil stays hot, 60-75 seconds per side until deep gold and springy. Drain on paper for 2 minutes.

Coating: melt 60 g butter. Brush each warm donut, then toss in 100 g caster sugar mixed with 2 tsp ground cinnamon until fully coated.

Glaze (optional): whisk 120 g icing sugar, 2 tbsp milk and 1/2 tsp vanilla until smooth; dip the tops and set 10 minutes. Serve warm."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
