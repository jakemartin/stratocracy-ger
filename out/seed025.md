# Scenario layout — seed 25

Rules source: `kb\rules.md`

## As generated
```
[1] M <T> P  P <T> W <F>
   M  P  P  P  W  P  P  W 
 P  W  M  M  P  W  W  P 
   P  W  P  W  W  W  P [2]
 M  ~  W  ~  ~  ~ <F> P 
   M  ~  ~  ~  P  P  P  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(0,0)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(6,4)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(5,0)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-FAIR-02 move-objective: (6,4) (0,2) Factory -> Factory at (0,2) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 2 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-PACE-02** (layer 2) at `(5,0)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (5,0) (2,3) Town -> Town at (2,3) (most distant objective moved from 4 MP to 8 MP off the nearest start; 2 further hex(es) rejected for unbalancing the objective share (R-FAIR))`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
[1] M <T> P  P  P  W <F>
   M  P  P  P  W  P  P  W 
<F> W  M  M  P  W  W  P 
   P  W <T> W  W  W  P [2]
 M  ~  W  ~  ~  ~  P  P 
   M  ~  ~  ~  P  P  P  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
