# Scenario layout — seed 20

Rules source: `kb\rules.md`

## As generated
```
 M  M  M <T> P  M  W  P 
   P  W  P  P  P  P  P [2]
 P  P  W  W  P  P <T> P 
   P  W <F> P  ~  P  P  W 
 W [1] P  ~ <F> ~  ~  P 
   P  P  P  P  ~  ~  ~  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(2,3)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (2,3) (2,2) Factory -> Factory at (2,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(6,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (6,2) (5,2) Town -> Town at (5,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 M  M  M <T> P  M  W  P 
   P  W  P  P  P  P  P [2]
 P  P <F> W  P <T> P  P 
   P  W  P  P  ~  P  P  W 
 W [1] P  ~ <F> ~  ~  P 
   P  P  P  P  ~  ~  ~  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
