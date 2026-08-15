# Scenario layout — seed 6

Rules source: `kb\rules.md`

## As generated
```
[1] P <T> ~  ~  P  P  P 
   W  ~  ~  ~  ~  ~  P  M 
 P  P  W  ~  ~  ~  W [2]
   M  P  P <F> ~  M  M  P 
 W  W <F> P  P  ~  P  P 
   P  P  P <T> P  M  P  M 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-01** (layer 2) at `(7,2)` — start P2 claims no objective — the opponent owns the whole economy at spawn (§2.7)
- **R-PACE-01** (layer 2) at `(2,0)` — Town costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed

Refiner: `R-FAIR-01 move-objective: (2,0) (5,0) Town -> Town at (5,0) (relocated into P2's reach — it now claims 1 objective(s), up from 0; 6 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — FAIL
- **R-FAIR-02** (layer 2) at `(7,2)` — start P2 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)

Refiner: `R-FAIR-02 move-objective: (2,4) (6,4) Factory -> Factory at (6,4) (relocated into P2's reach — it now claims 2 objective(s), up from 1; 7 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
[1] P  P  ~  ~ <T> P  P 
   W  ~  ~  ~  ~  ~  P  M 
 P  P  W  ~  ~  ~  W [2]
   M  P  P <F> ~  M  M  P 
 W  W  P  P  P  ~ <F> P 
   P  P  P <T> P  M  P  M 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
