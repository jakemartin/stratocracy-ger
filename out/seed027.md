# Scenario layout — seed 27

Rules source: `kb\rules.md`

## As generated
```
 W  W  M  P  P  P  P [2]
   P  W  P  P  P  P  P  P 
<T> W <T> M  W  W  W <F>
   W  P  M  P <F> P  W  P 
 P [1] W  W  ~  ~  ~  P 
   W  W  P  M  ~  ~  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(2,2)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(7,2)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (2,2) (2,1) Town -> Town at (2,1) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(7,2)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (7,2) (7,3) Factory -> Factory at (7,3) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W  W  M  P  P  P  P [2]
   P  W <T> P  P  P  P  P 
<T> W  P  M  W  W  W  P 
   W  P  M  P <F> P  W <F>
 P [1] W  W  ~  ~  ~  P 
   W  W  P  M  ~  ~  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
