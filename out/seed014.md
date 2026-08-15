# Scenario layout — seed 14

Rules source: `kb\rules.md`

## As generated
```
 P [1] M  M  W  W [2] P 
   M  P  P  M  P  W  P  P 
 W  M  P  P <F> P  P  P 
   P <T> P  P  W  ~  ~  ~ 
 P  W  M  W  ~  ~  ~  ~ 
   P  P <F> P  ~  P  ~ <T>
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(7,5)` — Town objective unreachable from start P1 (1,0) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(7,5)` — Town objective unreachable from start P2 (6,0) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (6,3) (7,4) Water -> Bridge (the only Water on the cheapest P1->(7,5) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P [1] M  M  W  W [2] P 
   M  P  P  M  P  W  P  P 
 W  M  P  P <F> P  P  P 
   P <T> P  P  W  ~  B  ~ 
 P  W  M  W  ~  ~  ~  B 
   P  P <F> P  ~  P  ~ <T>
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
