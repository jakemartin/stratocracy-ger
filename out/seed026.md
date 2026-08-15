# Scenario layout — seed 26

Rules source: `kb\rules.md`

## As generated
```
[1] P  W  P  P <T> W  P 
   P  M  M  W  P  M  M [2]
 ~  ~  ~  P  P  M  P  M 
   ~  M  P  M  P  ~  P  P 
 ~ <F> ~  ~  ~ <F> W  P 
   P  ~  P  W  W  P <T> P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(0,0)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)

Refiner: `R-FAIR-02 move-objective: (6,5) (3,0) Town -> Town at (3,0) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 4 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
[1] P  W <T> P <T> W  P 
   P  M  M  W  P  M  M [2]
 ~  ~  ~  P  P  M  P  M 
   ~  M  P  M  P  ~  P  P 
 ~ <F> ~  ~  ~ <F> W  P 
   P  ~  P  W  W  P  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
