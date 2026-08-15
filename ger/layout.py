"""The layout value object and the land-movement pathfinder.

The pathfinder is the instrument the whole pipeline rests on, so it takes its
passability from the ``RuleSet`` rather than from a literal. ``selftest.py``
drives it against a fixture whose only route is through Water and asserts it
refuses — an absence of paths proves nothing until the instrument is shown able
to find one.
"""

import heapq
import json

from . import hexgrid


class Layout(object):
    def __init__(self, width, height, tiles, starts, seed):
        self.width = width
        self.height = height
        self.tiles = tiles            # {(col,row): terrain name}
        self.starts = starts          # {"P1": (col,row), "P2": (col,row)}
        self.seed = seed

    def terrain(self, hex_):
        return self.tiles[hex_]

    def set_terrain(self, hex_, name):
        self.tiles[hex_] = name

    def objectives(self, rs):
        return sorted(h for h, t in self.tiles.items() if rs.is_objective(t))

    def neighbors(self, hex_):
        return hexgrid.neighbors(hex_[0], hex_[1], self.width, self.height)

    def to_dict(self, rs):
        return {
            "seed": self.seed,
            "width": self.width,
            "height": self.height,
            "coordinateSystem": "odd-r offset (col,row)",
            "rulesSource": rs.source,
            "starts": {k: list(v) for k, v in sorted(self.starts.items())},
            "objectives": [
                {"hex": list(h), "terrain": self.tiles[h]}
                for h in self.objectives(rs)
            ],
            "tiles": [
                {"hex": [c, r], "terrain": self.tiles[(c, r)]}
                for (c, r) in hexgrid.all_hexes(self.width, self.height)
            ],
        }

    def to_json(self, rs):
        return json.dumps(self.to_dict(rs), indent=2)

    def render(self, rs):
        """ASCII map. Uppercase initial per terrain; objectives bracketed."""
        glyph = {name: name[0].upper() for name in rs.terrains}
        glyph["Mountains"] = "M"
        glyph["Water"] = "~"
        lines = []
        for row in range(self.height):
            cells = []
            for col in range(self.width):
                h = (col, row)
                t = self.tiles[h]
                g = glyph[t]
                if h in self.starts.values():
                    label = [k for k, v in self.starts.items() if v == h][0]
                    g = label[-1]                      # "1" / "2"
                    cells.append("[%s]" % g)
                elif rs.is_objective(t):
                    cells.append("<%s>" % g)
                else:
                    cells.append(" %s " % g)
            pad = "  " if row % 2 else ""
            lines.append("%s%s%s" % (pad, "".join(cells), ""))
        legend = "  ".join("%s=%s" % (glyph[n], n) for n in sorted(rs.terrains))
        return "\n".join(lines) + "\n" + legend


def land_costs(layout, rs, source, water_cost=None):
    """Dijkstra from ``source`` over land movement. Cost is entry cost.

    ``water_cost=None`` is the rule: a land unit may not enter Water at all, and
    crosses only on a Bridge hex (§2.3). Passing an integer relaxes that — used
    *only* by the refiner to find where a bridge would have to go, never by the
    evaluator.
    """
    dist = {source: 0}
    prev = {}
    pq = [(0, source)]
    while pq:
        d, h = heapq.heappop(pq)
        if d > dist.get(h, float("inf")):
            continue
        for n in layout.neighbors(h):
            t = layout.terrain(n)
            if rs.is_land_passable(t):
                step = rs.move_cost(t)
            elif water_cost is not None:
                step = water_cost
            else:
                continue
            nd = d + step
            if nd < dist.get(n, float("inf")):
                dist[n] = nd
                prev[n] = h
                heapq.heappush(pq, (nd, n))
    return dist, prev


def trace(prev, source, target):
    if target != source and target not in prev:
        return None
    path = [target]
    while path[-1] != source:
        path.append(prev[path[-1]])
    path.reverse()
    return path
