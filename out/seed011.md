# Scenario layout — seed 11

Rules source: `kb\rules.md`

## As generated
```
 P  W  M <T> P  W <F> P 
  <T> W  W  W  W  P  P  P 
 P  P  P  W  M  W [2] W 
  [1] ~  ~  M  W  W  P  W 
 P  ~  ~  ~  P  P  P  W 
  <F> ~  ~  ~  ~  W  P  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(0,1)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(0,5)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (0,1) (0,0) Town -> Town at (0,0) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(0,5)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (0,5) (3,3) Factory -> Factory at (3,3) (pushed from 2 MP to 5 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(6,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (6,0) (4,0) Factory -> Factory at (4,0) (pushed from 2 MP to 4 MP off the nearest start)`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
<T> W  M <T><F> W  P  P 
   P  W  W  W  W  P  P  P 
 P  P  P  W  M  W [2] W 
  [1] ~  ~ <F> W  W  P  W 
 P  ~  ~  ~  P  P  P  W 
   P  ~  ~  ~  ~  W  P  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
