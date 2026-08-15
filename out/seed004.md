# Scenario layout — seed 4

Rules source: `kb\rules.md`

## As generated
```
 P  P  P <F> ~  W  P  P 
   P  ~  ~  ~  P <F> ~  ~ 
 W  ~ <T> ~  M  P  ~ <T>
   P  P  W  P  P  P  ~  P 
 P  W  M  P  P  W  P [2]
   P [1] P  P  P  W  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(7,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (7,2) (5,2) Town -> Town at (5,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  P  P <F> ~  W  P  P 
   P  ~  ~  ~  P <F> ~  ~ 
 W  ~ <T> ~  M <T> ~  P 
   P  P  W  P  P  P  ~  P 
 P  W  M  P  P  W  P [2]
   P [1] P  P  P  W  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
