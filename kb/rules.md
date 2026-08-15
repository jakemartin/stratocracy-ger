# kb/rules.md — Terrain rules for scenario-layout generation

**Provenance.** Ported from `stratocracy-content/Stratocracy_Prototype_GDD.md`
**§2.3 "Terrain (prototype set: 6 movement terrains + the capturable Factory
tile)"**, verified against the live GDD on 2026-08-14. §4.8 of the same document
pins the schema: *"Exactly seven rows (§2.3)"*, `MoveCost` is `int (0 =
impassable)`, `DefensePct` is `int, signed`, and `Capturable` is true for Town
and Factory.

This file is the **single source of truth for the pipeline**. `ger/rules.py`
parses the table below; no terrain constant is hardcoded in Python. If the GDD
moves, edit this file and the generator, evaluator and refiner all move with it.

## Terrain table

| Terrain | MoveCost | DefensePct | PassLand | PassAir | PassSea | Capturable | WaterCrossing |
|---|---|---|---|---|---|---|---|
| Plains | 1 | 0 | yes | yes | no | no | no |
| Woods | 2 | 20 | yes | yes | no | no | no |
| Mountains | 3 | 40 | yes | yes | no | no | no |
| Water | 0 | 0 | no | yes | yes | no | no |
| Town | 1 | 10 | yes | yes | no | yes | no |
| Bridge | 1 | -10 | yes | yes | no | no | yes |
| Factory | 1 | 15 | yes | yes | no | yes | no |

`MoveCost = 0` means impassable, per §4.8's column contract. `Water` therefore
carries cost 0 and `PassLand = no`; the cost column is not consulted for it.

## Derived facts the pipeline relies on

- **Objectives** are exactly the `Capturable` rows: **Town** and **Factory**.
  The GDD does not carry an "objective" column — objective-ness *is*
  capturability (§2.3 Town/Factory; §2.7 makes Factory the build/spawn and
  repair point).
- **Land passability** is `PassLand`, read from the table. Water is excluded by
  data, not by a Python `if`.
- **Bridge is the only water crossing.** §2.3's Bridge row reads: *the only hex
  a land unit crosses Water*. `WaterCrossing = yes` marks it. A land unit never
  enters a `Water` hex; it enters a `Bridge` hex that sits in the water body.

## Rules the evaluator enforces

Each has a stable ID. A failure is reported as `(rule_id, hex, detail)`.

| ID | Layer | Rule | GDD anchor |
|---|---|---|---|
| `R-REACH-01` | 1 | Every objective (Town, Factory) is reachable from **every** player start over land-passable hexes. | §2.3 Passable column |
| `R-BRIDGE-01` | 1 | Every `Bridge` hex is adjacent to at least one `Water` or `Bridge` hex — a bridge spans a crossing, it is not a stray tile. | §2.3 Bridge row ("crosses Water") |
| `R-PACE-01` | 2 | No objective sits at a movement cost below `MIN_OBJECTIVE_COST` from its nearest start — objectives are not adjacent freebies. | §2.13 lane pricing intent |
| `R-PACE-02` | 2 | At least one objective costs `FAR_OBJECTIVE_COST` or more from its nearest start — the map contains something worth marching for. | §2.13 lane pricing intent |
| `R-FAIR-01` | 2 | Every player start claims at least one objective — no player is shut out of the economy at spawn. A start *claims* an objective when it is the cheapest start to reach it; a tie is claimed by every start that ties. | §2.7 Fame economy |
| `R-FAIR-02` | 2 | Every player start claims at least `MIN_OBJECTIVE_SHARE_PCT` of the objectives, rounded up — not merely one. `R-FAIR-01` is the exclusion floor; this is the balance floor above it. | §2.7 Fame economy |

Layer 1 is correctness: a Layer 1 failure means the match cannot be played.
Layer 2 is pacing: a Layer 2 failure means the match is playable but degenerate.

## Tuning constants

| Constant | Value | Meaning |
|---|---|---|
| `MIN_OBJECTIVE_COST` | 3 | Cheapest legal movement cost from nearest start to any objective. |
| `FAR_OBJECTIVE_COST` | 5 | At least one objective must cost this much or more. |
| `MIN_OBJECTIVE_SHARE_PCT` | 40 | Percentage of all objectives each start must claim, rounded up. At 4 objectives this requires 2 — a 3–1 split fails. |
