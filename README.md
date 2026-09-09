# stratocracy-ger — Generate / Evaluate / Refine for hex battlefield layouts

A stdlib-only Python pipeline that generates Stratocracy scenario layouts, checks
them against the GDD's terrain rules, and repairs the ones that fail — one hex at
a time, with a hard stop at four refine passes.

```bash
python -m ger.pipeline --selftest      # 36 controls on the instruments
python -m ger.pipeline --seed 28       # one layout, full trace, artifacts in out/
python -m ger.pipeline --batch 30      # 30 seeds, summary table
```

No API key. No network. No third-party packages. Python 3.8+.

---

## 1. The content type

**Hex battlefield scenario layouts** — the terrain placement for a match: which
hexes are Plains, Woods, Mountains, Water, Town, Bridge or Factory, where each
player spawns, and where the capturable objectives sit.

Today this content is authored by hand. The three maps in GDD §2.13 (*Ferrum
Crossing*, *Longwater March*, *The Causeway*) exist as prose, with their movement
lanes priced by a human counting hexes against a movement budget. That works for
three maps. It does not survive thirty, and it has no mechanism at all for
catching the one mistake that matters.

## 2. The rule enforced

**GDD §2.3 — Water is closed to land units. Bridge is the only hex a land unit
crosses Water on** (move cost 1, defense **−10%**). Town and Factory are the
capturable tiles, and Factory is the build/spawn and repair point (§2.7).

Therefore, for a layout to be playable at all:

> Every Town and every Factory must be reachable from **every** player start,
> over land-passable terrain, with Bridges as the sole legal water crossing.

The §2.3 table is not restated in Python. It lives in [`kb/rules.md`](kb/rules.md),
parsed at load time by [`ger/rules.py`](ger/rules.py), and the loader refuses a
table that does not carry exactly seven rows — the count §4.8 pins — or that has
lost its `WaterCrossing` marker. Nothing downstream hardcodes a terrain name, a
move cost, or a passability flag. If the GDD moves, one file moves.

*(Verified against `stratocracy-content/Stratocracy_Prototype_GDD.md` §2.3 on
2026-08-14. The Bridge and Factory rows are current: Bridge 1 / −10%, Factory
1 / +15%. `kb/rules.md` in `stratocracy-content` had been found stale on exactly
this before, so this repo carries its own copy and self-tests the values.)*

## 3. The pipeline

### GENERATOR — [`ger/generator.py`](ger/generator.py)

Seeded, deterministic. Fills an 8×6 odd-r offset grid from a weighted land
table, then carves two contiguous Water bodies by random walk, plants two player
starts in opposite edge bands, and scatters two Factories and two Towns.

It is deliberately naive: **it does not know what reachability is.** A generator
that cannot produce the failure mode gives the evaluator nothing to catch. Water
is carved in bodies rather than scattered because a confetti of single water
hexes never blocks anything.

### EVALUATOR — [`ger/evaluator.py`](ger/evaluator.py)

Deterministic, no randomness, two layers, six rules. Every finding names the
exact hex and the exact rule ID, because that is the entire input the refiner gets.

| ID | Layer | Rule |
|---|---|---|
| `R-REACH-01` | 1 — correctness | Every objective reachable from every start over land-passable terrain. Dijkstra with per-hex entry cost. |
| `R-BRIDGE-01` | 1 — correctness | Every Bridge touches Water or another Bridge. A bridge spans a crossing; it is not a stray tile. |
| `R-PACE-01` | 2 — pacing | No objective sits below `MIN_OBJECTIVE_COST` (3 MP) from its nearest start — no turn-1 freebies. |
| `R-PACE-02` | 2 — pacing | At least one objective costs `FAR_OBJECTIVE_COST` (5 MP) or more — something is worth marching for. |
| `R-FAIR-01` | 2 — pacing | Every start **claims** at least one objective — no player is shut out of the economy at spawn. A start claims an objective when no start reaches it more cheaply; a tie is claimed by everyone who ties. |
| `R-FAIR-02` | 2 — pacing | Every start claims at least `MIN_OBJECTIVE_SHARE_PCT` (40%) of the objectives, rounded up — at four objectives that is two, so a 3–1 split fails. `R-FAIR-01` is the exclusion floor; this is the balance floor above it. |

Layer 2 is only evaluated once Layer 1 holds. Pacing numbers computed on a map
whose objectives are unreachable are noise.

### REFINER — [`ger/refiner.py`](ger/refiner.py)

Gets one finding — rule ID plus hex — and makes a **targeted** edit. It never
regenerates, and it repairs one finding per pass, because repairs interact: a new
bridge changes every movement cost on the map, so the layout is re-evaluated
between edits.

| Finding | Repair |
|---|---|
| `R-REACH-01` | Re-run the pathfinder with Water relaxed to cost 50 to see *where* a crossing would have to go, take the first contiguous run of Water on that route, and convert it to Bridge. If the objective is walled off even through Water, relocate it instead. |
| `R-BRIDGE-01` | Convert the stray Bridge to Plains. |
| `R-PACE-01` | Move that one objective to the nearest legal hex at or above the floor. |
| `R-PACE-02` | Move the most distant objective to the hex that maximises its nearest-start cost. |
| `R-FAIR-01`, `R-FAIR-02` | Same repair for both: hand the under-served start one more objective — take the one it is furthest from, place it on a hex that start claims, and accept the move only if it *strictly increases* that start's claim count and shuts nobody out. |

The relaxed-Water pathfinder is the refiner's alone. The evaluator never sees it —
its passability comes from `PassLand` in `kb/rules.md`, so §2.3 is enforced by
data, not by a Python `if`.

### CIRCUIT BREAKER — [`ger/pipeline.py`](ger/pipeline.py)

`MAX_REFINE_PASSES = 4`. On the fifth failing evaluation, or the first time the
refiner reports it has no legal repair, the run stops and emits an escalation that
names the unresolved hex and rule verbatim — and emits **no layout**:

```
ESCALATION — seed 9: layout not certified after 3 refine pass(es) (circuit breaker limit 4).
Unresolved:
  - rule R-PACE-02 at hex (3,0) — the most distant objective costs only 4 MP from
    its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is
    a short walk
Cause: the refiner has no legal repair for R-PACE-02 at (3,0) on this map.
Action required: a designer must resolve the hexes above, or the seed must be
discarded. The pipeline emits nothing.
```

That one is a genuine dead end, not a spin: it stopped with a pass still in hand,
because no hex on that map is 5 MP from its nearest start and there is nothing
legal left to try. The breaker says which hex and which rule either way.

> **Note on the budget.** The original build brief specified a maximum of three
> refine passes; this is set to **four**. The extra pass was requested after the
> measurement below showed most escalations at three were budget exhaustion
> rather than dead ends. Set `MAX_REFINE_PASSES = 3` in
> [`ger/pipeline.py`](ger/pipeline.py) to return to the brief's figure.

Across seeds 1–30: **28 accepted, 2 escalated**; over seeds 1–200, **181 accepted
(90%)**.

### What the escalations are telling you

The pacing constants live in `kb/rules.md`, not in code, because they are the
knob between yield and strictness. Measured over seeds 1–30:

| Configuration | Accepted | Escalations by rule |
|---|---|---|
| `FAR = 6`, 4 rules | 22/30 | 5 × `R-PACE-02`, 3 × `R-FAIR-01` |
| `FAR = 5`, 4 rules | 26/30 | 1 × `R-PACE-02`, 3 × `R-FAIR-01` |
| `FAR = 5`, 4 rules, both defects fixed | 29/30 | 1 × `R-PACE-02` |
| + `R-FAIR-02` at 40%, budget 3 | 25/30 | 4 × `R-PACE-02`, 1 × `R-FAIR-02` |
| **budget raised to 4** (current) | **28/30** | 1 × `R-PACE-02`, 1 × `R-FAIR-02` |

At 6 MP the gate was fighting the map size: an 8×6 grid with starts in opposite
edge bands rarely puts any hex 6 MP from its nearest start, so a quarter of seeds
failed on a threshold the generator could not reach. At 5 that pressure lifted and
`R-FAIR-01` became the binding constraint — and inspecting those three
escalations turned up two defects in this pipeline, not in the maps.

**Defect 1 — `R-FAIR-01` scored a tie as a loss.** Seed 10 has two objectives
that are *perfectly* equidistant (4–4 and 5–5 MP). `_nearest_cost` breaks ties
with `min(sorted(starts))`, which awarded both to P1 alphabetically, and the rule
then reported that P2 "is nearest to no objective — the opponent owns the whole
economy at spawn." That claim was false: half that map is dead-level contested.
The evaluator now computes a *set* of claimants per objective — every start
achieving the minimum cost — and `R-FAIR-01` fires only for a start that claims
nothing. An equidistant objective is the most contested thing on a map; it is not
a win for whichever start sorts first.

**Defect 2 — `_fix_pace_02` fought `R-FAIR-01`.** On seed 22, `R-FAIR-01` moved a
Town into P1's half at `(2,5)`; `R-PACE-02` then moved that same Town to `(0,2)`
to maximise distance-from-nearest-start, which handed it straight back to P2 —
water topology makes `(0,2)` cost P1 16 MP and P2 8 MP. Pass 3 re-raised
`R-FAIR-01` and the ceiling hit. `_fix_pace_02` now tries candidates
furthest-first and re-evaluates each one before committing, skipping any
destination that would shut a player out, and records how many it rejected.

Two honest notes on those fixes:

- The lookahead in defect 2 **never fires in seeds 1–30** — seed 22 is cured by
  the tie fix alone. It rejects a destination on seeds 114 and 242 of 400, and
  seed 114 is what the selftest pins it against, with a control asserting the hex
  it rejected really would have shut a player out. Untested repair code is worth
  less than no repair code, so it is exercised deliberately rather than assumed.
- **Seed 8 passed on the strength of a single tie.** Its four objectives cost
  P1/P2 15/8, 4/4, 7/3 and 10/3 MP: P1 claimed exactly one objective, and only by
  being equidistant. `R-FAIR-01` is a presence check — *is any player claiming
  nothing* — not a balance check, and a 3–1 split is inside its letter. That gap
  is what `R-FAIR-02` now closes.

### `R-FAIR-02` — the balance floor, and what it costs

`R-FAIR-01` asks whether a player is shut out. `R-FAIR-02` asks whether the split
is worth playing: each start must claim at least `MIN_OBJECTIVE_SHARE_PCT` (40%)
of the objectives, rounded up, so four objectives require two each and a 3–1 map
is refused. Both rules take the same repair, because both want the same thing —
one more claim for the under-served start.

At the then-current budget of 3 it cost **4 accepted seeds out of 30** (29 → 25),
which is the rule doing its job rather than a regression: seed 8 is now correctly
refused as the lopsided map it always was, and it escalates after a single pass
because there is no legal hex in P1's reach to move an objective onto. Raising the
budget to 4 (below) recovered 3 of those 4 — seed 8 is the one that stays refused,
as it should.

Adding the rule also surfaced a third instance of the same delta bug from earlier:
`_fix_fair` filtered destinations by their *current* terrain cost, so on seed 30
it dropped a Factory (move cost 1) onto a hex that was 3 MP out as Woods and 2 MP
out as a Factory — manufacturing an `R-PACE-01` violation the next pass had to
spend budget repairing. Fixed the same way as the others, worth 2 seeds on its
own. Three occurrences of one mistake in three repair paths is a design smell:
scoring a hex as it *is* rather than as it *will be* is the trap this pipeline
keeps falling into.

### Why the budget went from 3 to 4

At three passes, the escalations were mostly the pipeline running out of road
rather than the map being unfixable. Seed 30 was typical: it fixed `R-FAIR-02`,
then two separate `R-PACE-01` violations, and stopped with one fixable finding
left. Splitting the escalations by *how* they ended, over seeds 1–200:

| Budget | Accepted | Hit the ceiling | Ran out of legal repairs |
|---|---|---|---|
| 3 | 171/200 (86%) | 25 | 4 |
| **4** | **181/200 (90%)** | **12** | **7** |

The ceiling count halves and the dead-end count rises, which is the shape you
want: runs that used to be cut off mid-repair now get far enough to hit a real
wall and say so. The remaining escalations are more honest, not just fewer. In
seeds 1–30 both survivors — seed 8 on `R-FAIR-02`, seed 9 on `R-PACE-02` — end by
running out of legal repairs with budget still unspent.

A fifth pass was not tried. Twelve ceiling hits per 200 is the level at which the
breaker is still doing real work rather than rubber-stamping, and every extra pass
buys less while letting a layout drift further from what the generator produced.

---

## 4. The concrete catch — seed 28

This is the example the assignment asks for: something the evaluator caught that
a manual pass could plausibly have missed.

As generated (`[1]`/`[2]` = starts, `<F>`/`<T>` = objectives, `~` = Water):

```
 P  M  P  W  ~  M <F> P
   ~  W  W <F> ~  P  P <T>
[1] ~  P  W  ~  ~  P  P
   ~  P  P  ~  ~  M  P  P
 W  W  M <T> W  P  W  P
   M  P  P  P  P  M [2] W
```

Eyeballed, this map looks healthy. Both starts are on Plains. Four objectives are
spread over four different rows. There is a generous amount of open land, and the
water reads as scenic river fragments rather than a barrier.

The evaluator returned four Layer 1 findings:

```
R-REACH-01 [L1] (3,1) — Factory objective unreachable from start P1 (0,2)
R-REACH-01 [L1] (3,4) — Town    objective unreachable from start P1 (0,2)
R-REACH-01 [L1] (6,0) — Factory objective unreachable from start P1 (0,2)
R-REACH-01 [L1] (7,1) — Town    objective unreachable from start P1 (0,2)
```

**P1 was sealed in a spawn pocket.** The Water at `(1,1)`, `(1,2)` and `(1,3)`,
plus the map edge, closed off column 0 completely. Player 1 could not reach a
single objective on the map — could never capture, never build, never spawn a
unit. The match is unwinnable from the first turn, and nothing on the map looks
wrong: the sealing hexes are three ordinary water tiles that belong to a body
that also does legitimate work elsewhere.

This is the failure a manual pass misses. A designer scanning the map checks *are
there objectives, are they spread out, is there water for chokepoints* — all yes.
Catching this by eye means tracing a flood fill from each start by hand, on every
map, every time terrain moves. Nobody does that reliably at map thirty.

The refiner's repair was one hex:

```
R-REACH-01 build-bridge: (1,2) Water -> Bridge
  (the only Water on the cheapest P1->(3,1) route; §2.3 makes Bridge the sole
   land crossing)
```

One Bridge at `(1,2)` resolved **all four** findings at once, and pass 1 certified
the layout on all six rules. **One refine pass of four.** Full trace and JSON in
[`out/seed028.md`](out/seed028.md) and `out/seed028.layout.json`.

Note what the −10% defense on that Bridge now means: P1's only route off its
spawn runs across an exposed hex. The repair did not just restore connectivity,
it created the chokepoint §2.3 says bridges are for.

## 5. Controls, not a demo

`python -m ger.pipeline --selftest` runs 36 checks. The point of them is that **an
absence proves nothing until the instrument is shown able to speak.** An evaluator
that reported "unreachable" for everything would look identical to a correct one
on a broken map, so every negative check is paired with a positive control on the
*same* fixture:

- The pathfinder is shown reaching a Town in P1's own half (cost 1) **before** its
  failure to reach the Factory across the river is credited.
- A Bridge is then placed on the single blocking hex of that same fixture, and the
  route is shown to open at cost 3.
- `R-REACH-01` is shown firing on the blocked fixture **and** falling silent on
  the bridged one.
- The seven-row guard in `rules.py` is fed a tampered six-row table and must
  reject it.
- The refiner is checked for being targeted: it may only change hexes that were
  Water, and no more than two of them.
- `R-FAIR-01` is shown silent on a dead-tied objective **and** still firing when
  one start is genuinely nearer — a rule that stopped firing entirely would pass
  the first check alone.
- `_fix_pace_02`'s lookahead is replayed against seed 114, with a control that
  first confirms the destination it rejected would in fact have unbalanced the
  objective share.
- `R-FAIR-02` is shown firing on a hand-built 3–1 split **and** silent on a 2–2
  one, with a third control confirming `R-FAIR-01` is satisfied by that same 3–1
  map — which is the whole reason the second rule exists.

## 6. Rubric mapping

| Requirement | Where it lives | How to see it |
|---|---|---|
| Content type generated manually/inconsistently today | §1 above | GDD §2.13's three hand-priced maps |
| GDD rule every artifact must satisfy | [`kb/rules.md`](kb/rules.md), parsed by [`ger/rules.py`](ger/rules.py) | `--selftest` asserts the §2.3 values |
| Generator | [`ger/generator.py`](ger/generator.py) | `--seed N`, "As generated" block |
| Evaluator, deterministic | [`ger/evaluator.py`](ger/evaluator.py) | 6 rule IDs, no RNG; Dijkstra in [`ger/layout.py`](ger/layout.py) |
| Layer 2 verifier (pacing not degenerate) | `R-PACE-01`, `R-PACE-02`, `R-FAIR-01`, `R-FAIR-02` | gated behind Layer 1 |
| Refiner gets exact coords + rule | [`ger/refiner.py`](ger/refiner.py), `refine()` | every `Action` prints hex, before, after, why |
| Targeted fix, no full regeneration | `_fix_reach` bridges one run; relocations move one objective | selftest: "changed no more than 2 hexes" |
| Circuit breaker (brief: 3; set to 4, see note) | `MAX_REFINE_PASSES` in [`ger/pipeline.py`](ger/pipeline.py) | `--seed 9` escalates |
| Escalation names the unresolved hex/rule | `_escalate()` | §3 above, verbatim output |
| ReadMe: type, rule, concrete catch | §1, §2, §4 | seed 28 |

## 7. Layout

```
kb/rules.md          the §2.3 terrain table — single source of truth
ger/rules.py         parser + guards (7 rows, WaterCrossing present)
ger/hexgrid.py       odd-r offset coords, adjacency via axial
ger/layout.py        Layout value object + land Dijkstra
ger/generator.py     GENERATOR
ger/evaluator.py     EVALUATOR (6 rules, 2 layers)
ger/refiner.py       REFINER (targeted repairs)
ger/pipeline.py      orchestration + circuit breaker + CLI
ger/selftest.py      36 controls
out/                 per-seed trace (.md) and certified layout (.layout.json)
layoutger.config.json  not used by this package — see §8
```

## 8. This pipeline was extracted into a plugin

The reusable half of this repo now ships as **`layout-ger-kit`** in the
[`ue-agent-kit`](https://github.com/jakemartin/ue-agent-kit) marketplace. The
loop, the six rules, the two layers and the circuit breaker are the same; what
changed is that every value this package holds as a Python literal — the grid
size, the land weights, the objective counts, the start bands, the glyph
overrides, the pass budget and the pinned terrain values — moved into a
project-side config. Without one the kit **refuses at exit 2** rather than
inventing a world.

`layoutger.config.json` is that config for this project. It reproduces this
package's constants exactly, including the RNG draw order for start placement,
which is why the kit's batch tables and all 58 written artifacts come out
byte-identical to this package's own output.

**Nothing in `ger/` changed, and this file is inert to it.** Both run side by
side:

```bash
python -m ger.pipeline --batch 30            # this package, unchanged
python -m layoutger.pipeline . --batch 30    # the kit, reading the config above
```

The kit's package is called `layoutger` for a specific reason. It was `ger`
for a day, and Python puts the working directory ahead of `PYTHONPATH` for
`-m` — so running the kit from inside *this* directory silently loaded *this*
package instead. Two of its three commands failed on unknown arguments, but
`--selftest` printed a green pass, because the extraction had made the two
programs byte-identical on exactly that output.
