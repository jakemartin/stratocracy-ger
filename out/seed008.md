# Scenario layout — seed 8

Rules source: `kb\rules.md`

## As generated
```
 P  P  P <T> P  M  P  P 
   ~  P  ~  ~  P  W <T> W 
 ~  ~  ~ <F> W  P  P  P 
   ~  ~  ~  P  M  P  W  P 
[1] P  ~  ~ <F> P [2] P 
   P  W  P  P  W  P  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-01** (layer 2) at `(0,4)` — start P1 claims no objective — the opponent owns the whole economy at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(4,4)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-01 move-objective: (3,0) (2,5) Town -> Town at (2,5) (relocated into P1's reach — it now claims 1 objective(s), up from 0; 3 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-FAIR-02** (layer 2) at `(0,4)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(4,4)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(3,2)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: no legal repair for R-FAIR-02.

## Outcome — ESCALATED

```
ESCALATION — seed 8: layout not certified after 1 refine pass(es) (circuit breaker limit 4).
Unresolved:
  - rule R-FAIR-02 at hex (0,4) — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
  - rule R-PACE-01 at hex (4,4) — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
  - rule R-PACE-02 at hex (3,2) — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk
Cause: the refiner has no legal repair for R-FAIR-02 at (0,4) on this map.
Action required: a designer must resolve the hexes above, or the seed must be discarded. The pipeline emits nothing.
```
