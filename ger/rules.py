"""Parses ``kb/rules.md`` into the terrain model the pipeline runs on.

Nothing downstream hardcodes a terrain name, a move cost, or a passability flag.
If the GDD's §2.3 table changes, ``kb/rules.md`` changes and the generator,
evaluator and refiner change with it.
"""

import os
import re

KB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kb", "rules.md")

_BOOL = {"yes": True, "no": False, "true": True, "false": False}

_TERRAIN_COLUMNS = [
    "Terrain",
    "MoveCost",
    "DefensePct",
    "PassLand",
    "PassAir",
    "PassSea",
    "Capturable",
    "WaterCrossing",
]


class Terrain(object):
    __slots__ = tuple(c.lower() for c in _TERRAIN_COLUMNS)

    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)

    def __repr__(self):
        return "<Terrain %s cost=%s land=%s>" % (self.terrain, self.movecost, self.passland)


class RuleSet(object):
    def __init__(self, terrains, constants, source):
        self.terrains = terrains                      # name -> Terrain
        self.constants = constants                    # name -> int
        self.source = source
        self.land_passable = frozenset(
            n for n, t in terrains.items() if t.passland)
        self.objectives = frozenset(
            n for n, t in terrains.items() if t.capturable)
        self.water_crossings = frozenset(
            n for n, t in terrains.items() if t.watercrossing)
        self.impassable_to_land = frozenset(
            n for n, t in terrains.items() if not t.passland)

    def move_cost(self, name):
        return self.terrains[name].movecost

    def is_land_passable(self, name):
        return self.terrains[name].passland

    def is_objective(self, name):
        return self.terrains[name].capturable

    def const(self, name):
        return self.constants[name]


def _split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _parse_tables(text):
    """Every pipe table in the document, as (header, rows)."""
    tables = []
    header = None
    rows = None
    for raw in text.splitlines():
        line = raw.strip()
        is_row = line.startswith("|") and line.endswith("|") and line.count("|") >= 2
        if not is_row:
            if header is not None and rows:
                tables.append((header, rows))
            header, rows = None, None
            continue
        cells = _split_row(line)
        if header is None:
            header, rows = cells, []
        elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            continue                                  # the ---|--- separator
        else:
            rows.append(cells)
    if header is not None and rows:
        tables.append((header, rows))
    return tables


def load(path=KB_PATH):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()

    tables = _parse_tables(text)

    terrain_rows = None
    const_rows = None
    for header, rows in tables:
        if header == _TERRAIN_COLUMNS:
            terrain_rows = rows
        elif header[:2] == ["Constant", "Value"]:
            const_rows = rows

    if terrain_rows is None:
        raise ValueError(
            "%s: no terrain table with columns %s" % (path, _TERRAIN_COLUMNS))
    if const_rows is None:
        raise ValueError("%s: no tuning-constant table" % path)

    terrains = {}
    for cells in terrain_rows:
        if len(cells) != len(_TERRAIN_COLUMNS):
            raise ValueError("%s: terrain row has %d cells, expected %d: %r"
                             % (path, len(cells), len(_TERRAIN_COLUMNS), cells))
        name = cells[0]
        kw = {"terrain": name, "movecost": int(cells[1]), "defensepct": int(cells[2])}
        for col, cell in zip(_TERRAIN_COLUMNS[3:], cells[3:]):
            key = cell.strip().lower()
            if key not in _BOOL:
                raise ValueError("%s: %s.%s is %r, expected yes/no"
                                 % (path, name, col, cell))
            kw[col.lower()] = _BOOL[key]
        if name in terrains:
            raise ValueError("%s: duplicate terrain row %r" % (path, name))
        terrains[name] = Terrain(**kw)

    constants = {}
    for cells in const_rows:
        constants[cells[0].strip("`")] = int(cells[1])

    rs = RuleSet(terrains, constants, path)

    # The GDD pins the row count in §4.8: "Exactly seven rows (§2.3)". A silent
    # drop would make the generator quietly stop emitting a terrain.
    if len(terrains) != 7:
        raise ValueError("%s: %d terrain rows, GDD §4.8 pins exactly 7"
                         % (path, len(terrains)))
    if not rs.water_crossings:
        raise ValueError("%s: no terrain marked WaterCrossing — §2.3 requires "
                         "Bridge to be the land route across Water" % path)
    for needed in ("MIN_OBJECTIVE_COST", "FAR_OBJECTIVE_COST",
                   "MIN_OBJECTIVE_SHARE_PCT"):
        if needed not in constants:
            raise ValueError("%s: missing tuning constant %s" % (path, needed))
    return rs
