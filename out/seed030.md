# Scenario layout — seed 30

Rules source: `kb\rules.md`

## As generated
```
 W [1] W  P  W  W  ~  P 
   P  P  P  W  ~  ~  ~  ~ 
 W  P  P  ~  ~  ~  W <F>
   W <F> W  ~  P  P  P  W 
 M  P  M  P  W  P  M  P 
   W  W <T> W <T> P [2] P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(1,0)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(4,5)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-02 move-objective: (7,2) (3,0) Factory -> Factory at (3,0) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 8 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(4,5)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (4,5) (3,5) Town -> Town at (3,5) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-02** (layer 2) at `(2,5)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (2,5) (1,5) Town -> Town at (1,5) (most distant objective moved from 4 MP to 5 MP off the nearest start; 1 further hex(es) rejected for unbalancing the objective share (R-FAIR))`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W [1] W <F> W  W  ~  P 
   P  P  P  W  ~  ~  ~  ~ 
 W  P  P  ~  ~  ~  W  P 
   W <F> W  ~  P  P  P  W 
 M  P  M  P  W  P  M  P 
   W <T> P <T> P  P [2] P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
