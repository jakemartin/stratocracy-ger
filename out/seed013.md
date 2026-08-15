# Scenario layout — seed 13

Rules source: `kb\rules.md`

## As generated
```
 P  P  M  ~  P  W  P  M 
   P  ~  ~ <F> ~ <T> P  W 
 P  M  P  P  ~  P  M  W 
   P [1] P  P  P  P  M <T>
 P  P  P <F> ~  ~ [2] W 
   P  M  P  ~  ~  ~  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(3,4)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(7,3)` — the most distant objective costs only 3 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (3,4) (2,0) Factory -> Factory at (2,0) (pushed from 2 MP to 5 MP off the nearest start)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  P <F> ~  P  W  P  M 
   P  ~  ~ <F> ~ <T> P  W 
 P  M  P  P  ~  P  M  W 
   P [1] P  P  P  P  M <T>
 P  P  P  P  ~  ~ [2] W 
   P  M  P  ~  ~  ~  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
