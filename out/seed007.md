# Scenario layout — seed 7

Rules source: `kb\rules.md`

## As generated
```
[1] P  P  W  P  P  W  P 
   P  W  P  W  P <F> P  P 
 P  P  P  ~  W  P  P <F>
   P  ~  ~  W  W  P  W  W 
 P  ~  ~  ~  W <T> ~ [2]
  <T> ~  ~  ~  ~  W  ~  ~ 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-FAIR-02** (layer 2) at `(0,0)` — start P1 claims 1 of 4 objectives; MIN_OBJECTIVE_SHARE_PCT of 40% requires 2 — the economy is lopsided at spawn (§2.7)

Refiner: `R-FAIR-02 move-objective: (5,4) (0,3) Town -> Town at (0,3) (relocated into P1's reach — it now claims 2 objective(s), up from 1; 5 placement(s) rejected for not improving the share or shutting a player out)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
[1] P  P  W  P  P  W  P 
   P  W  P  W  P <F> P  P 
 P  P  P  ~  W  P  P <F>
  <T> ~  ~  W  W  P  W  W 
 P  ~  ~  ~  W  P  ~ [2]
  <T> ~  ~  ~  ~  W  ~  ~ 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
