# Scenario layout — seed 21

Rules source: `kb\rules.md`

## As generated
```
 P  P  M  P <F> P  ~ <T>
   W  W  P  W  W  P  ~  ~ 
 P [1] P  P  ~  M <F> ~ 
   M  P  P  ~  M  ~  W  P 
 P  P  W <T> ~  P  W [2]
   P  P  M  ~  ~  ~  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(7,0)` — Town objective unreachable from start P1 (1,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(7,0)` — Town objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (6,0) Water -> Bridge (the only Water on the cheapest P1->(7,0) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  P  M  P <F> P  B <T>
   W  W  P  W  W  P  ~  ~ 
 P [1] P  P  ~  M <F> ~ 
   M  P  P  ~  M  ~  W  P 
 P  P  W <T> ~  P  W [2]
   P  P  M  ~  ~  ~  W  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
