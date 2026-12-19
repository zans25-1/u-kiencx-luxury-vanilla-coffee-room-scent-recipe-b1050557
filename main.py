#!/usr/bin/env python3
"""Velvet Roast: a luxury vanilla-coffee room scent from kitchen staples."""

import os

ENTRY = """Velvet Roast — Vanilla-Coffee Room Scent (room only, never on skin)

In a small saucepan combine 500 ml water, 18 g whole medium-roast coffee beans, lightly cracked, 1 vanilla pod split lengthways (or 2 tsp pure vanilla extract, stirred in off the heat), 1 tsp cacao powder, 1 tsp light brown sugar, one 5 cm strip of orange zest (no pith) and a pinch of sea salt to round the coffee's edge.
Simmer uncovered on the lowest heat 20 minutes, never boiling. Top up with 100 ml hot water hourly, up to 3 hours; never leave unattended or let it dry. Strain, cool, discard; do not drink.
Scent: neither note leads — espresso warmth folded into creamy vanilla, cacao the dark seam between them, orange a bright thread on top. The first quiet minute in a grand-hotel cafe, before the cups arrive."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
