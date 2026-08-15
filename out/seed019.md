# Scenario layout — seed 19

Rules source: `kb\rules.md`

## As generated
```
 M  P <F> P  W  P  P  ~ 
   W  P  W  P <T> ~  ~  ~ 
 P [1] P  P  ~  ~  ~ <T>
   W  W  P  ~  P  ~  W  W 
 P  M  P  ~  ~  P  P [2]
   M <F> ~  ~  P  W  P  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(1,5)` — Factory objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(2,0)` — Factory objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(4,1)` — Town objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(7,2)` — Town objective unreachable from start P1 (1,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (3,3) Water -> Bridge (the only Water on the cheapest P2->(1,5) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — FAIL
- **R-FAIR-02** (layer 2) at `(7,4)` — start P2 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(2,0)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,1)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-FAIR-02 move-objective: (2,0) (4,3) Factory -> Factory at (4,3) (relocated into P2's reach — it now claims 2 objective(s), up from 1; 6 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 2 — FAIL
- **R-PACE-02** (layer 2) at `(4,1)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (4,1) (6,0) Town -> Town at (6,0) (most distant objective moved from 4 MP to 6 MP off the nearest start)`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 M  P  P  P  W  P <T> ~ 
   W  P  W  P  P  ~  ~  ~ 
 P [1] P  P  ~  ~  ~ <T>
   W  W  P  B <F> ~  W  W 
 P  M  P  ~  ~  P  P [2]
   M <F> ~  ~  P  W  P  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
