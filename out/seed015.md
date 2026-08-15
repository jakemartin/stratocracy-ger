# Scenario layout — seed 15

Rules source: `kb\rules.md`

## As generated
```
 P  ~ <T> ~  P <F> P  P 
   ~  M  ~  ~  ~  ~ [2] P 
 ~  M  ~ <F> P  P  P  P 
   P [1] P  P  P <T> W  P 
 P  W  W  P  W  P  W  W 
   P  P  W  P  M  W  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(3,2)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(5,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(5,3)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (3,2) (4,2) Factory -> Factory at (4,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(5,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(5,3)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (5,0) (4,0) Factory -> Factory at (4,0) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(5,3)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (5,3) (4,3) Town -> Town at (4,3) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  ~ <T> ~ <F> P  P  P 
   ~  M  ~  ~  ~  ~ [2] P 
 ~  M  ~  P <F> P  P  P 
   P [1] P  P <T> P  W  P 
 P  W  W  P  W  P  W  W 
   P  P  W  P  M  W  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
