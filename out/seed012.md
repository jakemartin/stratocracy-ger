# Scenario layout — seed 12

Rules source: `kb\rules.md`

## As generated
```
 W  P <T> W <F> P  P  P 
   P  P  W  P  W  W  M  W 
 P [1] P  W  W <F> P  P 
   P  P  P  P  W  P  P  W 
 M  P  ~  P  ~ <T> ~  W 
   W  ~  ~  ~  ~  ~  ~ [2]
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(2,0)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (2,0) (3,0) Town -> Town at (3,0) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W  P  P <T><F> P  P  P 
   P  P  W  P  W  W  M  W 
 P [1] P  W  W <F> P  P 
   P  P  P  P  W  P  P  W 
 M  P  ~  P  ~ <T> ~  W 
   W  ~  ~  ~  ~  ~  ~ [2]
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
