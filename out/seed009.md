# Scenario layout — seed 9

Rules source: `kb\rules.md`

## As generated
```
[1] W  P  P  P <F> M  P 
   P <F> W  W  ~  P [2] W 
 M  P  M  ~  ~  ~  ~  ~ 
   P  P  P  ~  P  P  ~  ~ 
<T> P  M  M  P  M  P <T>
   P  M  P  M  P  P  M  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(6,1)` — start P2 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(1,1)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(5,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-02 move-objective: (7,4) (4,0) Town -> Town at (4,0) (relocated into P2's reach — it now claims 2 objective(s), up from 1; 3 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(1,1)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(5,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(0,4)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (1,1) (2,1) Factory -> Factory at (2,1) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(5,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(0,4)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (5,0) (3,0) Factory -> Factory at (3,0) (pushed from 2 MP to 4 MP off the nearest start)`

### Pass 3 — FAIL
- **R-PACE-02** (layer 2) at `(3,0)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: no legal repair for R-PACE-02.

## Outcome — ESCALATED

```
ESCALATION — seed 9: layout not certified after 3 refine pass(es) (circuit breaker limit 4).
Unresolved:
  - rule R-PACE-02 at hex (3,0) — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk
Cause: the refiner has no legal repair for R-PACE-02 at (3,0) on this map.
Action required: a designer must resolve the hexes above, or the seed must be discarded. The pipeline emits nothing.
```
