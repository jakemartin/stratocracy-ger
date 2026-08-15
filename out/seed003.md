# Scenario layout — seed 3

Rules source: `kb\rules.md`

## As generated
```
 P  W  W  P  P  W  W  ~ 
   W  P  W  P  W  ~  ~  ~ 
[1] M  W  W <T> W  ~  W 
   P  P  W  P  W  ~  ~  P 
 M  M  P  ~  ~ <F> P  P 
   M <F> ~ <T> ~  ~ [2] M 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(3,5)` — Town objective unreachable from start P1 (0,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(3,5)` — Town objective unreachable from start P2 (6,5) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (2,5) Water -> Bridge (the only Water on the cheapest P1->(3,5) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(5,4)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (5,4) (4,3) Factory -> Factory at (4,3) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  W  W  P  P  W  W  ~ 
   W  P  W  P  W  ~  ~  ~ 
[1] M  W  W <T> W  ~  W 
   P  P  W  P <F> ~  ~  P 
 M  M  P  ~  ~  P  P  P 
   M <F> B <T> ~  ~ [2] M 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
