# Scenario layout — seed 17

Rules source: `kb\rules.md`

## As generated
```
 W  P  P  P <F> P  M [2]
   M  W  W  P  P <T> P  P 
 M  P <F> W <T> W  M  M 
   ~  ~  ~  P  P  P  P  M 
[1] ~  ~  ~  P  W  P  M 
   W  P  ~  P  P  W  W  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(2,2)` — Factory objective unreachable from start P1 (0,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(4,0)` — Factory objective unreachable from start P1 (0,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(4,2)` — Town objective unreachable from start P1 (0,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(5,1)` — Town objective unreachable from start P1 (0,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (0,3) Water -> Bridge (the only Water on the cheapest P1->(2,2) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — FAIL
- **R-FAIR-02** (layer 2) at `(0,4)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(5,1)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,2)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-FAIR-02 move-objective: (5,1) (1,5) Town -> Town at (1,5) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 2 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 2 — FAIL
- **R-PACE-02** (layer 2) at `(4,2)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (4,2) (7,5) Town -> Town at (7,5) (most distant objective moved from 4 MP to 9 MP off the nearest start)`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W  P  P  P <F> P  M [2]
   M  W  W  P  P  P  P  P 
 M  P <F> W  P  W  M  M 
   B  ~  ~  P  P  P  P  M 
[1] ~  ~  ~  P  W  P  M 
   W <T> ~  P  P  W  W <T>
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
