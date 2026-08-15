"""Controls for the instruments, not a demo.

An evaluator that returns "unreachable" for everything would look identical to a
correct one on a broken map. So every negative check here is paired with a
positive control on the *same* fixture: the pathfinder must be shown able to
find the route before its failure to find one means anything.
"""

import os
import tempfile

from . import evaluator, hexgrid, refiner, rules
from .layout import Layout, land_costs

FAILURES = []


def check(name, cond, detail=""):
    if cond:
        print("  ok   %s" % name)
    else:
        print("  FAIL %s%s" % (name, (" — " + detail) if detail else ""))
        FAILURES.append(name)


def _fixture(rs, bridge_at=None):
    """5x3, a full column of Water at col 2. P1 west, P2 east.

    Town (1,1) sits in P1's half; Factory (3,1) sits across the water.
    """
    width, height = 5, 3
    tiles = {h: "Plains" for h in hexgrid.all_hexes(width, height)}
    for row in range(height):
        tiles[(2, row)] = "Water"
    tiles[(1, 1)] = "Town"
    tiles[(3, 1)] = "Factory"
    if bridge_at:
        tiles[bridge_at] = "Bridge"
    return Layout(width, height, tiles, {"P1": (0, 1), "P2": (4, 1)}, seed=-1)


def test_hexgrid(rs):
    w, h = 8, 6
    sym = True
    for a in hexgrid.all_hexes(w, h):
        for b in hexgrid.neighbors(a[0], a[1], w, h):
            if a not in hexgrid.neighbors(b[0], b[1], w, h):
                sym = False
    check("adjacency is symmetric", sym)
    interior = [c for c in hexgrid.all_hexes(w, h)
                if 1 <= c[0] <= w - 2 and 1 <= c[1] <= h - 2]
    check("interior hexes have exactly 6 neighbours",
          all(len(hexgrid.neighbors(c[0], c[1], w, h)) == 6 for c in interior))


def test_rules_are_data(rs):
    check("7 terrain rows loaded (GDD §4.8)", len(rs.terrains) == 7)
    check("Bridge is the only WaterCrossing", rs.water_crossings == {"Bridge"})
    check("objectives are exactly Town+Factory",
          rs.objectives == {"Town", "Factory"})
    check("Water is closed to land", not rs.is_land_passable("Water"))
    check("Bridge cost 1 / defense -10 (GDD §2.3)",
          rs.move_cost("Bridge") == 1 and rs.terrains["Bridge"].defensepct == -10)
    check("Factory cost 1 / defense +15 (GDD §2.3)",
          rs.move_cost("Factory") == 1 and rs.terrains["Factory"].defensepct == 15)

    # Control: the row-count guard must actually fire, or it proves nothing.
    with open(rs.source, "r", encoding="utf-8") as fh:
        text = fh.read()
    tampered = text.replace("| Woods | 2 | 20 | yes | yes | no | no | no |\n", "")
    fd, path = tempfile.mkstemp(suffix=".md")
    os.close(fd)
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(tampered)
        fired = False
        try:
            rules.load(path)
        except ValueError:
            fired = True
        check("row-count guard rejects a 6-row table", fired)
    finally:
        os.unlink(path)


def test_pathfinder_control(rs):
    """The negative and its control, on the same fixture."""
    blocked = _fixture(rs)
    dist, _ = land_costs(blocked, rs, blocked.starts["P1"])

    # Positive control first: the instrument can find a route in its own half.
    check("control — pathfinder reaches the Town on P1's side",
          dist.get((1, 1)) == 1, "got %r" % dist.get((1, 1)))
    # Only now does the negative mean anything.
    check("Water blocks P1 from the Factory across the river",
          (3, 1) not in dist)

    bridged = _fixture(rs, bridge_at=(2, 1))
    dist2, _ = land_costs(bridged, rs, bridged.starts["P1"])
    check("a Bridge on the same hex opens the crossing",
          dist2.get((3, 1)) == 3, "got %r" % dist2.get((3, 1)))


def test_evaluator_catches_the_failure_mode(rs):
    blocked = _fixture(rs)
    rep = evaluator.evaluate(blocked, rs)
    reach = [f for f in rep.findings if f.rule == "R-REACH-01"]
    check("R-REACH-01 fires on the unreachable Factory",
          any(f.hex == (3, 1) for f in reach))
    check("R-REACH-01 names the start it fired for",
          all("start" in f.context for f in reach))

    bridged = _fixture(rs, bridge_at=(2, 1))
    rep2 = evaluator.evaluate(bridged, rs)
    check("control — R-REACH-01 is silent once the bridge exists",
          not [f for f in rep2.findings if f.rule == "R-REACH-01"])

    stray = _fixture(rs, bridge_at=(2, 1))
    stray.set_terrain((0, 0), "Bridge")
    rep3 = evaluator.evaluate(stray, rs)
    check("R-BRIDGE-01 fires on a bridge that spans nothing",
          any(f.rule == "R-BRIDGE-01" and f.hex == (0, 0) for f in rep3.findings))


def test_refiner_is_targeted(rs):
    blocked = _fixture(rs)
    before = dict(blocked.tiles)
    rep = evaluator.evaluate(blocked, rs)
    action, finding = refiner.refine(blocked, rs, rep)
    check("refiner returns an action for R-REACH-01", action is not None)
    changed = [h for h in before if before[h] != blocked.tiles[h]]
    check("refiner changed at least one hex", len(changed) >= 1)
    check("every changed hex was Water",
          all(before[h] == "Water" for h in changed),
          "changed %s" % [hexgrid.fmt(h) for h in changed])
    check("refiner changed no more than 2 hexes (targeted, not regenerated)",
          len(changed) <= 2, "changed %d" % len(changed))
    rep2 = evaluator.evaluate(blocked, rs)
    check("R-REACH-01 is resolved after one refine pass",
          not [f for f in rep2.findings if f.rule == "R-REACH-01"])


def test_fair01_counts_ties_as_contested(rs):
    """A dead-equal objective belongs to both players, not to whoever sorts first."""
    width, height = 5, 3

    def one_factory_at(hex_):
        tiles = {h: "Plains" for h in hexgrid.all_hexes(width, height)}
        tiles[hex_] = "Factory"
        return Layout(width, height, tiles, {"P1": (0, 1), "P2": (4, 1)}, seed=-2)

    tied = one_factory_at((2, 1))
    c1 = land_costs(tied, rs, tied.starts["P1"])[0][(2, 1)]
    c2 = land_costs(tied, rs, tied.starts["P2"])[0][(2, 1)]
    check("control — the fixture objective really is equidistant",
          c1 == c2 == 2, "P1=%r P2=%r" % (c1, c2))
    check("R-FAIR-01 is silent on a dead-tied objective",
          not [f for f in evaluator.evaluate(tied, rs).findings
               if f.rule == "R-FAIR-01"])

    # Control: the rule must still fire when the objective is genuinely one-sided.
    lopsided = one_factory_at((1, 1))
    fired = [f for f in evaluator.evaluate(lopsided, rs).findings
             if f.rule == "R-FAIR-01"]
    check("control — R-FAIR-01 still fires when P1 is genuinely nearer",
          len(fired) == 1 and fired[0].context.get("start") == "P2",
          "got %s" % [str(f) for f in fired])


def test_fair02_share_threshold(rs):
    """The balance floor above R-FAIR-01's exclusion floor."""
    width, height = 9, 3

    def factories_at(hexes):
        tiles = {h: "Plains" for h in hexgrid.all_hexes(width, height)}
        for h in hexes:
            tiles[h] = "Factory"
        return Layout(width, height, tiles, {"P1": (0, 1), "P2": (8, 1)}, seed=-3)

    pct = rs.const("MIN_OBJECTIVE_SHARE_PCT")
    check("control — the share threshold is a percentage, read from kb/rules.md",
          pct == 40, "got %r" % pct)

    # 3 of 4 objectives sit in P2's half: P1 claims one. R-FAIR-01 is satisfied
    # (nobody claims nothing) but the split is 3-1, which is what R-FAIR-02 is for.
    lopsided = factories_at([(2, 1), (6, 1), (6, 0), (6, 2)])
    rep = evaluator.evaluate(lopsided, rs)
    check("control — R-FAIR-01 is satisfied on a 3-1 split",
          not [f for f in rep.findings if f.rule == "R-FAIR-01"])
    fired = [f for f in rep.findings if f.rule == "R-FAIR-02"]
    check("R-FAIR-02 fires on a 3-1 split", len(fired) == 1)
    check("R-FAIR-02 names the under-served start and the arithmetic",
          bool(fired) and fired[0].context == {"start": "P1", "claimed": 1,
                                               "required": 2},
          "got %r" % (fired[0].context if fired else None))

    # Control: an even split must be silent, or the rule is just always-on.
    even = factories_at([(2, 1), (2, 0), (6, 1), (6, 0)])
    check("control — R-FAIR-02 is silent on a 2-2 split",
          not [f for f in evaluator.evaluate(even, rs).findings
               if f.rule.startswith("R-FAIR")])


def test_pace02_lookahead_refuses_to_shut_a_player_out(rs):
    """Seed 114 is the case where the furthest hex is also an unfair one."""
    from . import generator
    from .refiner import _nearest_cost_as, _relocation_candidates

    layout = generator.generate(114, rs)
    pending = None
    for _ in range(4):
        rep = evaluator.evaluate(layout, rs)
        if rep.passed:
            break
        pending = sorted(rep.findings, key=lambda f: (f.layer, f.rule, f.hex))[0]
        if pending.rule == "R-PACE-02":
            break
        refiner.refine(layout, rs, rep)
    check("seed 114 replays to a pending R-PACE-02 repair",
          pending is not None and pending.rule == "R-PACE-02")
    if pending is None or pending.rule != "R-PACE-02":
        return

    kind = layout.terrain(pending.hex)
    cands, cost_maps = _relocation_candidates(layout, rs)
    scored = sorted(
        ((_nearest_cost_as(cost_maps, layout, rs, h, kind)[1], h) for h in cands),
        reverse=True)
    naive = scored[0][1]

    # Control: the hex a naive "maximise distance" refiner would pick really
    # does shut a player out. Without this the lookahead proves nothing.
    was = layout.terrain(naive)
    layout.set_terrain(pending.hex, "Plains")
    layout.set_terrain(naive, kind)
    unfair = [f for f in evaluator.evaluate(layout, rs).findings
              if f.rule.startswith("R-FAIR")]
    layout.set_terrain(pending.hex, kind)
    layout.set_terrain(naive, was)
    check("control — the furthest hex %s would unbalance the objective share"
          % hexgrid.fmt(naive), bool(unfair),
          "no R-FAIR finding on the naive choice")

    action, _ = refiner.refine(layout, rs, evaluator.evaluate(layout, rs))
    check("lookahead refused it and recorded the rejection",
          action is not None and "rejected for unbalancing" in action.why,
          "got %r" % (str(action) if action else None))
    check("the destination it chose is not the unfair one",
          action is not None and naive not in action.hexes)
    check("the objective share is balanced after the repair",
          not [f for f in evaluator.evaluate(layout, rs).findings
               if f.rule.startswith("R-FAIR")])


def test_determinism(rs):
    from . import generator
    a = generator.generate(42, rs)
    b = generator.generate(42, rs)
    check("same seed -> identical layout", a.tiles == b.tiles and a.starts == b.starts)
    c = generator.generate(43, rs)
    check("different seed -> different layout", a.tiles != c.tiles)


def main():
    rs = rules.load()
    for fn in (test_hexgrid, test_rules_are_data, test_pathfinder_control,
               test_evaluator_catches_the_failure_mode, test_refiner_is_targeted,
               test_fair01_counts_ties_as_contested, test_fair02_share_threshold,
               test_pace02_lookahead_refuses_to_shut_a_player_out,
               test_determinism):
        print(fn.__name__)
        fn(rs)
    print("")
    if FAILURES:
        print("SELFTEST FAILED — %d check(s): %s" % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("SELFTEST PASSED")
    return 0
