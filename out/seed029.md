# Scenario layout — seed 29

Rules source: `kb\rules.md`

## As generated
```
 W  P  P  W <F> P  P  W 
   P  P  P  P  P  P  P  W 
 P  P  P  W  ~  W [2] P 
   M  P <T> ~  ~  P  P  M 
 M [1] ~  ~  ~  ~ <T> P 
   P  ~  ~ <F> P  W  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(1,4)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(2,3)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,4)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-02 move-objective: (3,5) (0,1) Factory -> Factory at (0,1) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 4 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(2,3)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,4)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,0)` — the most distant objective costs only 3 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (2,3) (2,1) Town -> Town at (2,1) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(6,4)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,0)` — the most distant objective costs only 3 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (6,4) (6,5) Town -> Town at (6,5) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 3 — FAIL
- **R-PACE-02** (layer 2) at `(6,5)` — the most distant objective costs only 3 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (6,5) (3,5) Town -> Town at (3,5) (most distant objective moved from 3 MP to 6 MP off the nearest start)`

### Pass 4 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W  P  P  W <F> P  P  W 
  <F> P <T> P  P  P  P  W 
 P  P  P  W  ~  W [2] P 
   M  P  P  ~  ~  P  P  M 
 M [1] ~  ~  ~  ~  P  P 
   P  ~  ~ <T> P  W  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 4 of 4.
