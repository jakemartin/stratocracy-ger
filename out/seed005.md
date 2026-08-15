# Scenario layout — seed 5

Rules source: `kb\rules.md`

## As generated
```
 W  P <T> P  ~ <F> W  W 
   P  W  M  ~  W  P  P  P 
 P [1] P  ~ <F> P  W  P 
   P  M  P  ~  ~  ~  M <T>
 P  M  P  P  ~  ~ [2] P 
   P  P  P  P  ~  P  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(2,0)` — Town objective unreachable from start P2 (6,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(4,2)` — Factory objective unreachable from start P1 (1,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(5,0)` — Factory objective unreachable from start P1 (1,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(7,3)` — Town objective unreachable from start P1 (1,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (4,5) Water -> Bridge (the only Water on the cheapest P2->(2,0) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — FAIL
- **R-FAIR-02** (layer 2) at `(1,2)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(7,3)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-02 move-objective: (4,2) (0,5) Factory -> Factory at (0,5) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 9 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(7,3)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-PACE-01 move-objective: (7,3) (7,2) Town -> Town at (7,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W  P <T> P  ~ <F> W  W 
   P  W  M  ~  W  P  P  P 
 P [1] P  ~  P  P  W <T>
   P  M  P  ~  ~  ~  M  P 
 P  M  P  P  ~  ~ [2] P 
  <F> P  P  P  B  P  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
