# Scenario layout — seed 1

Rules source: `kb\rules.md`

## As generated
```
 P  W  M  P  P <T> W  M 
   P  ~  ~  ~  P  P  W  P 
[1] P <F> ~  ~  P <T> P 
   P  M  P  ~  P  P  P  P 
 P  W  W  ~  P  M  P [2]
   M  P  W <F> M  P  W  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(0,2)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(2,2)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-02 move-objective: (6,2) (2,3) Town -> Town at (2,3) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 7 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(2,2)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (2,2) (2,0) Factory -> Factory at (2,0) (pushed from 2 MP to 4 MP off the nearest start)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  W <F> P  P <T> W  M 
   P  ~  ~  ~  P  P  W  P 
[1] P  P  ~  ~  P  P  P 
   P  M <T> ~  P  P  P  P 
 P  W  W  ~  P  M  P [2]
   M  P  W <F> M  P  W  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
