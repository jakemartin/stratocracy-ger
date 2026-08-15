"""GENERATOR — a random 8x6 scenario layout.

Deliberately naive: it does not know about reachability. Water is carved as
contiguous bodies (a random walk) because a scatter of single water hexes never
blocks anything, and a generator that cannot produce the failure mode gives the
evaluator nothing to catch.
"""

import random

from . import hexgrid
from .layout import Layout

DEFAULT_WIDTH = 8
DEFAULT_HEIGHT = 6

# Land fill weights. Water is not in this table — it is carved afterwards.
LAND_WEIGHTS = (("Plains", 58), ("Woods", 27), ("Mountains", 15))

WATER_BODIES = 2
WATER_BODY_SIZE = (5, 9)
OBJECTIVES = (("Factory", 2), ("Town", 2))


def _weighted(rng, table):
    total = sum(w for _, w in table)
    roll = rng.randrange(total)
    for name, w in table:
        roll -= w
        if roll < 0:
            return name
    return table[-1][0]


def _carve_water(rng, tiles, width, height):
    for _ in range(WATER_BODIES):
        cur = (rng.randrange(width), rng.randrange(height))
        for _ in range(rng.randint(*WATER_BODY_SIZE)):
            tiles[cur] = "Water"
            nbrs = hexgrid.neighbors(cur[0], cur[1], width, height)
            cur = rng.choice(nbrs)


def _place_starts(rng, tiles, width, height):
    """P1 in the west band, P2 in the east band. Both stand on Plains."""
    p1 = (rng.randrange(0, 2), rng.randrange(height))
    p2 = (rng.randrange(width - 2, width), rng.randrange(height))
    for h in (p1, p2):
        tiles[h] = "Plains"
    return {"P1": p1, "P2": p2}


def _place_objectives(rng, tiles, starts, width, height):
    taken = set(starts.values())
    for name, count in OBJECTIVES:
        placed = 0
        attempts = 0
        while placed < count and attempts < 500:
            attempts += 1
            h = (rng.randrange(width), rng.randrange(height))
            if h in taken:
                continue
            if any(n in taken for n in hexgrid.neighbors(h[0], h[1], width, height)):
                continue                     # keep objectives off each other
            tiles[h] = name
            taken.add(h)
            placed += 1
        if placed < count:
            raise RuntimeError("generator could not place %d %s" % (count, name))


def generate(seed, rs, width=DEFAULT_WIDTH, height=DEFAULT_HEIGHT):
    rng = random.Random(seed)
    tiles = {}
    for h in hexgrid.all_hexes(width, height):
        tiles[h] = _weighted(rng, LAND_WEIGHTS)
    _carve_water(rng, tiles, width, height)
    starts = _place_starts(rng, tiles, width, height)
    _place_objectives(rng, tiles, starts, width, height)
    return Layout(width, height, tiles, starts, seed)
