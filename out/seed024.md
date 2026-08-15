# Scenario layout — seed 24

Rules source: `kb\rules.md`

## As generated
```
 M  P  W <T> P  P  P  P 
   M [1] P  M  M  ~  M <F>
 M  M  ~  ~  ~  ~ [2] P 
   P  ~ <F> ~  ~  P  M  P 
 W  P  ~  M <T> W  P  M 
   P  P  P  W  W  P  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(1,1)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(3,0)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(7,1)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-02 move-objective: (2,3) (4,0) Factory -> Factory at (4,0) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 5 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(3,0)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(7,1)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,4)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (3,0) (4,1) Town -> Town at (4,1) (pushed from 2 MP to 4 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(7,1)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,4)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (7,1) (7,0) Factory -> Factory at (7,0) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 3 — FAIL
- **R-PACE-02** (layer 2) at `(4,4)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (4,4) (2,3) Town -> Town at (2,3) (most distant objective moved from 4 MP to 8 MP off the nearest start)`

### Pass 4 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 M  P  W  P <F> P  P <F>
   M [1] P  M <T> ~  M  P 
 M  M  ~  ~  ~  ~ [2] P 
   P  ~ <T> ~  ~  P  M  P 
 W  P  ~  M  P  W  P  M 
   P  P  P  W  W  P  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 4 of 4.
