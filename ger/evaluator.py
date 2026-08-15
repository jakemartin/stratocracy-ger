"""EVALUATOR — deterministic. Two layers, six rules, no randomness.

Layer 1 is correctness (`R-REACH-01`, `R-BRIDGE-01`): a failure means the match
cannot be played. Layer 2 is pacing and balance (`R-PACE-01`, `R-PACE-02`,
`R-FAIR-01`, `R-FAIR-02`): a failure means the match is playable but degenerate.

Every finding names the exact hex and the exact rule, because that is the whole
input the refiner gets.
"""

from . import hexgrid
from .layout import land_costs

INF = float("inf")


class Finding(object):
    def __init__(self, rule, layer, hex_, detail, context=None):
        self.rule = rule
        self.layer = layer
        self.hex = hex_
        self.detail = detail
        self.context = context or {}

    def __str__(self):
        return "%s [L%d] %s — %s" % (
            self.rule, self.layer, hexgrid.fmt(self.hex), self.detail)

    def to_dict(self):
        return {"rule": self.rule, "layer": self.layer,
                "hex": list(self.hex), "detail": self.detail}


class Report(object):
    def __init__(self, findings, cost_maps):
        self.findings = findings
        self.cost_maps = cost_maps          # start id -> {hex: cost}

    @property
    def passed(self):
        return not self.findings

    def layer(self, n):
        return [f for f in self.findings if f.layer == n]

    def __str__(self):
        if self.passed:
            return "PASS — all rules satisfied"
        return "FAIL — %d finding(s)\n%s" % (
            len(self.findings), "\n".join("  " + str(f) for f in self.findings))


def evaluate(layout, rs):
    cost_maps = {}
    for sid, shex in sorted(layout.starts.items()):
        dist, _ = land_costs(layout, rs, shex)
        cost_maps[sid] = dist

    findings = []
    objectives = layout.objectives(rs)

    # --- Layer 1 ---------------------------------------------------------
    # R-REACH-01: every objective reachable from every start.
    for obj in objectives:
        for sid in sorted(layout.starts):
            if cost_maps[sid].get(obj, INF) == INF:
                findings.append(Finding(
                    "R-REACH-01", 1, obj,
                    "%s objective unreachable from start %s %s over "
                    "land-passable terrain (§2.3: Water is closed to land; "
                    "Bridge is the only crossing)"
                    % (layout.terrain(obj), sid, hexgrid.fmt(layout.starts[sid])),
                    {"start": sid}))

    # R-BRIDGE-01: a bridge spans a crossing.
    for h, t in sorted(layout.tiles.items()):
        if t not in rs.water_crossings:
            continue
        nbr_terrain = {layout.terrain(n) for n in layout.neighbors(h)}
        if not (nbr_terrain & rs.impassable_to_land) and not (nbr_terrain & rs.water_crossings):
            findings.append(Finding(
                "R-BRIDGE-01", 1, h,
                "Bridge touches no Water and no other Bridge — it spans "
                "nothing (§2.3 Bridge row)"))

    # --- Layer 2 (only meaningful once Layer 1 holds) --------------------
    if any(f.layer == 1 for f in findings):
        return Report(findings, cost_maps)

    min_cost = rs.const("MIN_OBJECTIVE_COST")
    far_cost = rs.const("FAR_OBJECTIVE_COST")

    # A tie is a contested objective, not a win for whichever start sorts first.
    # Every start that achieves the minimum cost claims it.
    nearest_cost = {}
    claimants = {}
    for obj in objectives:
        best = min(cost_maps[s][obj] for s in layout.starts)
        nearest_cost[obj] = best
        claimants[obj] = {s for s in sorted(layout.starts)
                          if cost_maps[s][obj] == best}

    # R-PACE-01: no objective is an adjacent freebie.
    for obj in objectives:
        cost = nearest_cost[obj]
        who = "/".join(sorted(claimants[obj]))
        if cost < min_cost:
            findings.append(Finding(
                "R-PACE-01", 2, obj,
                "%s costs %d MP from nearest start %s, below the "
                "MIN_OBJECTIVE_COST floor of %d — taken on turn 1 unopposed"
                % (layout.terrain(obj), cost, who, min_cost),
                {"start": sorted(claimants[obj])[0], "cost": cost}))

    # R-PACE-02: something is worth marching for.
    if objectives:
        furthest = max(nearest_cost.values())
        if furthest < far_cost:
            far_obj = max(objectives, key=lambda o: (nearest_cost[o], o))
            findings.append(Finding(
                "R-PACE-02", 2, far_obj,
                "the most distant objective costs only %d MP from its nearest "
                "start; FAR_OBJECTIVE_COST requires at least %d — every "
                "objective is a short walk"
                % (furthest, far_cost),
                {"cost": furthest}))

    # R-FAIR-01: nobody is shut out. A start that merely *ties* for an objective
    # is not shut out of it — an equidistant objective is the most contested
    # thing on the map, and calling it the opponent's is a false positive.
    counts = {sid: 0 for sid in layout.starts}
    for who in claimants.values():
        for sid in who:
            counts[sid] += 1

    shut_out = set()
    for sid in sorted(layout.starts):
        if counts[sid] == 0:
            shut_out.add(sid)
            findings.append(Finding(
                "R-FAIR-01", 2, layout.starts[sid],
                "start %s claims no objective — the opponent owns the whole "
                "economy at spawn (§2.7)" % sid,
                {"start": sid}))

    # R-FAIR-02: claiming *one* objective out of four is not a share. The floor
    # is a percentage of the objective count, rounded up. A start already
    # reported by R-FAIR-01 is not reported twice — it has the same repair.
    if objectives:
        pct = rs.const("MIN_OBJECTIVE_SHARE_PCT")
        required = -(-len(objectives) * pct // 100)      # ceil
        for sid in sorted(layout.starts):
            if sid in shut_out or counts[sid] >= required:
                continue
            findings.append(Finding(
                "R-FAIR-02", 2, layout.starts[sid],
                "start %s claims %d of %d objectives; MIN_OBJECTIVE_SHARE_PCT "
                "of %d%% requires %d — the economy is lopsided at spawn (§2.7)"
                % (sid, counts[sid], len(objectives), pct, required),
                {"start": sid, "claimed": counts[sid], "required": required}))

    return Report(findings, cost_maps)
