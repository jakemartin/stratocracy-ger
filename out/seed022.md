# Scenario layout — seed 22

Rules source: `kb\rules.md`

## As generated
```
 P  P  P  W  P  P <F> P 
  <T> W  P  P  P  P  P  P 
 W  ~  ~  ~  M  P [2] P 
   ~ [1] ~ <T> P  P  P  P 
 ~  ~  W  ~  M  W  P  M 
   P  W  P  P  P  P <F> M 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-01** (layer 2) at `(1,3)` — start P1 claims no objective — the opponent owns the whole economy at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(6,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-01 move-objective: (0,1) (2,5) Town -> Town at (2,5) (relocated into P1's reach — it now claims 1 objective(s), up from 0; 1 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-FAIR-02** (layer 2) at `(1,3)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(6,0)` — Factory costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(6,5)` — the most distant objective costs only 3 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-FAIR-02 move-objective: (6,0) (1,5) Factory -> Factory at (1,5) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 1 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 2 — FAIL
- **R-PACE-02** (layer 2) at `(6,5)` — the most distant objective costs only 3 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (6,5) (0,2) Factory -> Factory at (0,2) (most distant objective moved from 3 MP to 8 MP off the nearest start)`

### Pass 3 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  P  P  W  P  P  P  P 
   P  W  P  P  P  P  P  P 
<F> ~  ~  ~  M  P [2] P 
   ~ [1] ~ <T> P  P  P  P 
 ~  ~  W  ~  M  W  P  M 
   P <F><T> P  P  P  P  M 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 3 of 4.
