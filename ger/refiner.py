"""REFINER — targeted repair. Never regenerates.

It is handed one `Finding` at a time: the exact hex and the exact rule. Every
action it takes edits **one hex**, or the minimum contiguous run of hexes a
bridge needs, and it records what it changed and why. If it cannot repair a
finding it says so and returns the finding untouched, so the circuit breaker
escalates a real dead end instead of spinning.
"""

from . import hexgrid
from .layout import land_costs, trace

INF = float("inf")
WATER_RELAX_COST = 50           # only the refiner may cross Water, to see where
                                # a bridge would have to go


class Action(object):
    def __init__(self, rule, kind, hexes, before, after, why):
        self.rule = rule
        self.kind = kind
        self.hexes = hexes
        self.before = before
        self.after = after
        self.why = why

    def __str__(self):
        where = " ".join(hexgrid.fmt(h) for h in self.hexes)
        return "%s %s: %s %s -> %s (%s)" % (
            self.rule, self.kind, where, self.before, self.after, self.why)

    def to_dict(self):
        return {"rule": self.rule, "action": self.kind,
                "hexes": [list(h) for h in self.hexes],
                "before": self.before, "after": self.after, "why": self.why}


def _relocation_candidates(layout, rs):
    """Land hexes that are free to hold an objective and reachable everywhere."""
    cost_maps = {}
    for sid, shex in sorted(layout.starts.items()):
        cost_maps[sid], _ = land_costs(layout, rs, shex)
    starts = set(layout.starts.values())
    out = []
    for h in sorted(layout.tiles):
        t = layout.terrain(h)
        if h in starts or not rs.is_land_passable(t) or rs.is_objective(t):
            continue
        if t in rs.water_crossings:
            continue                      # never bury a crossing under a town
        if any(cost_maps[s].get(h, INF) == INF for s in cost_maps):
            continue
        out.append(h)
    return out, cost_maps


def _nearest_cost(cost_maps, h):
    sid = min(sorted(cost_maps), key=lambda s: cost_maps[s].get(h, INF))
    return sid, cost_maps[sid].get(h, INF)


def _nearest_cost_as(cost_maps, layout, rs, h, kind):
    """Nearest-start cost of ``h`` *after* it is rewritten to hold ``kind``.

    Scoring a candidate at its current terrain and then dropping a Factory
    (move cost 1) on it is how the refiner used to overshoot: a Woods hex 6 MP
    out becomes a Factory hex 5 MP out the moment the edit lands, and the next
    evaluation re-raises the rule the move was meant to close. The entry cost of
    ``h`` is the only term that changes, and it changes by the same amount for
    every start, so the correction is exact and the nearest start is preserved.
    """
    delta = rs.move_cost(kind) - rs.move_cost(layout.terrain(h))
    sid, cost = _nearest_cost(cost_maps, h)
    return sid, (cost + delta if cost != INF else INF)


def _move_objective(layout, rs, obj_hex, dest, rule, why):
    kind = layout.terrain(obj_hex)
    layout.set_terrain(obj_hex, "Plains")
    layout.set_terrain(dest, kind)
    return Action(rule, "move-objective", [obj_hex, dest], kind,
                  "%s at %s" % (kind, hexgrid.fmt(dest)), why)


def _fix_reach(layout, rs, finding):
    """Bridge the water that blocks this start from this objective."""
    sid = finding.context["start"]
    shex = layout.starts[sid]
    obj = finding.hex

    dist, prev = land_costs(layout, rs, shex, water_cost=WATER_RELAX_COST)
    path = trace(prev, shex, obj)
    if path is None:
        # Not even a relaxed route: the objective is walled off by the map edge
        # or sits on an isolated shard. Relocate it instead of bridging.
        cands, cost_maps = _relocation_candidates(layout, rs)
        kind = layout.terrain(obj)
        cands = [h for h in cands
                 if _nearest_cost_as(cost_maps, layout, rs, h, kind)[1]
                 >= rs.const("MIN_OBJECTIVE_COST")]
        if not cands:
            return None
        dest = min(cands, key=lambda h: (abs(h[0] - obj[0]) + abs(h[1] - obj[1]), h))
        return _move_objective(layout, rs, obj, dest, finding.rule,
                               "no route to %s exists even through Water; "
                               "objective relocated" % hexgrid.fmt(obj))

    water_on_path = [h for h in path if not rs.is_land_passable(layout.terrain(h))]
    if not water_on_path:
        return None

    # The first contiguous run of Water along the path — one crossing, not a
    # causeway down the whole river.
    run = [water_on_path[0]]
    for h in water_on_path[1:]:
        if h in layout.neighbors(run[-1]):
            run.append(h)
        else:
            break

    crossing = next(iter(sorted(rs.water_crossings)))
    for h in run:
        layout.set_terrain(h, crossing)

    # A single-hex crossing with no water left beside it is a drained puddle,
    # not a bridge: R-BRIDGE-01 would reject it on the next pass.
    drained = []
    for h in run:
        nbr = {layout.terrain(n) for n in layout.neighbors(h)}
        if not (nbr & rs.impassable_to_land) and not (nbr & rs.water_crossings):
            layout.set_terrain(h, "Plains")
            drained.append(h)

    if drained:
        return Action(finding.rule, "drain-puddle", drained, "Water", "Plains",
                      "isolated Water hex on the %s->%s route; a %s here would "
                      "span nothing (R-BRIDGE-01)"
                      % (sid, hexgrid.fmt(obj), crossing))
    return Action(finding.rule, "build-bridge", run, "Water", crossing,
                  "the only Water on the cheapest %s->%s route; §2.3 makes "
                  "%s the sole land crossing" % (sid, hexgrid.fmt(obj), crossing))


def _fix_bridge(layout, rs, finding):
    layout.set_terrain(finding.hex, "Plains")
    return Action(finding.rule, "remove-stray-bridge", [finding.hex],
                  "Bridge", "Plains",
                  "no adjacent Water or Bridge — nothing to span")


def _fix_pace_01(layout, rs, finding):
    cands, cost_maps = _relocation_candidates(layout, rs)
    floor = rs.const("MIN_OBJECTIVE_COST")
    obj = finding.hex
    kind = layout.terrain(obj)
    cands = [h for h in cands
             if _nearest_cost_as(cost_maps, layout, rs, h, kind)[1] >= floor]
    if not cands:
        return None
    dest = min(cands, key=lambda h: (abs(h[0] - obj[0]) + abs(h[1] - obj[1]), h))
    landed = _nearest_cost_as(cost_maps, layout, rs, dest, kind)[1]
    return _move_objective(
        layout, rs, obj, dest, finding.rule,
        "pushed from %d MP to %d MP off the nearest start"
        % (finding.context["cost"], landed))


def _fix_pace_02(layout, rs, finding):
    """Push the most distant objective further out — without shutting a player out.

    Maximising distance-from-nearest-start in isolation is how this used to
    oscillate: the hex furthest from *everyone* can still sit in one player's
    half once the water is accounted for, so the move would undo a `R-FAIR-01`
    repair from an earlier pass and the two rules would trade the same objective
    until the circuit breaker fired. Candidates are now tried furthest-first and
    each one is re-evaluated before it is committed.
    """
    from . import evaluator          # local: evaluator must not import refiner

    cands, cost_maps = _relocation_candidates(layout, rs)
    if not cands:
        return None
    src = finding.hex
    kind = layout.terrain(src)
    scored = sorted(
        ((_nearest_cost_as(cost_maps, layout, rs, h, kind)[1], h) for h in cands),
        reverse=True)

    far = rs.const("FAR_OBJECTIVE_COST")
    rejected = 0
    for reach, dest in scored:
        if reach < far:
            break                      # sorted descending — nothing left is far enough
        was_dest = layout.terrain(dest)
        layout.set_terrain(src, "Plains")
        layout.set_terrain(dest, kind)
        unfair = [f for f in evaluator.evaluate(layout, rs).findings
                  if f.rule.startswith("R-FAIR")]
        layout.set_terrain(src, kind)
        layout.set_terrain(dest, was_dest)
        if unfair:
            rejected += 1
            continue
        note = ("most distant objective moved from %d MP to %d MP off the "
                "nearest start" % (finding.context["cost"], reach))
        if rejected:
            note += ("; %d further hex(es) rejected for unbalancing the "
                     "objective share (R-FAIR)" % rejected)
        return _move_objective(layout, rs, src, dest, finding.rule, note)
    return None                        # no hex is both far enough and fair


def _claims(cost_maps, h, sid):
    """``sid`` claims ``h`` when no start reaches it more cheaply. Ties claim."""
    c = cost_maps[sid].get(h, INF)
    return c != INF and all(c <= cost_maps[s].get(h, INF) for s in cost_maps)


def _claim_counts(layout, rs):
    cost_maps = {}
    for sid, shex in sorted(layout.starts.items()):
        cost_maps[sid], _ = land_costs(layout, rs, shex)
    counts = {sid: 0 for sid in layout.starts}
    for obj in layout.objectives(rs):
        best = min(cost_maps[s].get(obj, INF) for s in cost_maps)
        if best == INF:
            continue
        for sid in cost_maps:
            if cost_maps[sid].get(obj, INF) == best:
                counts[sid] += 1
    return counts, cost_maps


def _fix_fair(layout, rs, finding):
    """Hand one objective to the under-served start. Serves R-FAIR-01 and -02.

    Both rules want the same thing — ``under`` must claim more objectives — so
    both take the same repair, and the only difference is how many passes it
    runs for. The move is accepted when it *strictly increases* that player's
    claim count and shuts nobody out; requiring the whole rule to close in one
    move would escalate a map that just needs a second pass.
    """
    from . import evaluator          # local: evaluator must not import refiner

    under = finding.context["start"]
    floor = rs.const("MIN_OBJECTIVE_COST")
    objectives = layout.objectives(rs)
    if not objectives:
        return None

    before, cost_maps = _claim_counts(layout, rs)
    cands, _ = _relocation_candidates(layout, rs)
    targets = sorted((h for h in cands if _claims(cost_maps, h, under)),
                     key=lambda h: (cost_maps[under][h], h))
    if not targets:
        return None

    # Give up whichever objective this player is furthest from first.
    unclaimed = sorted((o for o in objectives if not _claims(cost_maps, o, under)),
                       key=lambda o: (-cost_maps[under].get(o, INF), o))
    rejected = 0
    for src in unclaimed:
        kind = layout.terrain(src)
        for dest in targets:
            if dest == src:
                continue
            # Score the hex as it will be *after* the edit. Filtering on its
            # current terrain is how this used to drop a Factory (move cost 1)
            # onto a Woods hex 3 MP out and manufacture the R-PACE-01 violation
            # the next pass then had to spend a pass repairing.
            if _nearest_cost_as(cost_maps, layout, rs, dest, kind)[1] < floor:
                rejected += 1
                continue
            was = layout.terrain(dest)
            layout.set_terrain(src, "Plains")
            layout.set_terrain(dest, kind)
            after, _ = _claim_counts(layout, rs)
            shuts_out = [f for f in evaluator.evaluate(layout, rs).findings
                         if f.rule == "R-FAIR-01"]
            layout.set_terrain(src, kind)
            layout.set_terrain(dest, was)
            if shuts_out or after[under] <= before[under]:
                rejected += 1
                continue
            note = ("relocated into %s's reach — it now claims %d objective(s), "
                    "up from %d" % (under, after[under], before[under]))
            if rejected:
                note += ("; %d placement(s) rejected for not improving the "
                         "share or shutting a player out" % rejected)
            return _move_objective(layout, rs, src, dest, finding.rule, note)
    return None


_HANDLERS = {
    "R-REACH-01": _fix_reach,
    "R-BRIDGE-01": _fix_bridge,
    "R-PACE-01": _fix_pace_01,
    "R-PACE-02": _fix_pace_02,
    "R-FAIR-01": _fix_fair,
    "R-FAIR-02": _fix_fair,
}


def refine(layout, rs, report):
    """Repair the highest-priority finding. Returns (action, finding).

    One finding per pass: repairs interact (a new bridge changes every cost in
    the map), so re-evaluating between edits is what keeps the fixes targeted.
    """
    ordered = sorted(report.findings, key=lambda f: (f.layer, f.rule, f.hex))
    finding = ordered[0]
    handler = _HANDLERS.get(finding.rule)
    if handler is None:
        return None, finding
    return handler(layout, rs, finding), finding
