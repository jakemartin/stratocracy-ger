# Scenario layout — seed 23

Rules source: `kb\rules.md`

## As generated
```
 M  P  P  P  W  P [2] P 
   W  P  P  M  P  P  P  P 
 P  W  W <T> P <T> M  W 
   P <F> W  W  ~  ~  ~  M 
[1] P  P  W <F> ~  ~  ~ 
   P  M  P  W  M  P  W  ~ 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(1,3)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(5,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (1,3) (2,3) Factory -> Factory at (2,3) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(5,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (5,2) (4,2) Town -> Town at (4,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 M  P  P  P  W  P [2] P 
   W  P  P  M  P  P  P  P 
 P  W  W <T><T> P  M  W 
   P  P <F> W  ~  ~  ~  M 
[1] P  P  W <F> ~  ~  ~ 
   P  M  P  W  M  P  W  ~ 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
