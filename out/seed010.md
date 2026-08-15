# Scenario layout — seed 10

Rules source: `kb\rules.md`

## As generated
```
 W  P  P  ~  W  P  P  W 
   W <F> ~  P <T> W  W  P 
 P  P  M  ~  P  ~  ~  ~ 
   ~  ~  ~  P <T> ~  W  P 
 ~ [1] W  P  P  ~ [2] P 
   P  W  P <F> W  P  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(1,1)` — Factory objective unreachable from start P1 (1,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(1,1)` — Factory objective unreachable from start P2 (6,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (0,3) Water -> Bridge (the only Water on the cheapest P1->(1,1) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 W  P  P  ~  W  P  P  W 
   W <F> ~  P <T> W  W  P 
 P  P  M  ~  P  ~  ~  ~ 
   B  ~  ~  P <T> ~  W  P 
 ~ [1] W  P  P  ~ [2] P 
   P  W  P <F> W  P  P  P 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
