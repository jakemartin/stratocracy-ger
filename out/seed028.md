# Scenario layout — seed 28

Rules source: `kb\rules.md`

## As generated
```
 P  M  P  W  ~  M <F> P 
   ~  W  W <F> ~  P  P <T>
[1] ~  P  W  ~  ~  P  P 
   ~  P  P  ~  ~  M  P  P 
 W  W  M <T> W  P  W  P 
   M  P  P  P  P  M [2] W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(3,1)` — Factory objective unreachable from start P1 (0,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(3,4)` — Town objective unreachable from start P1 (0,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(6,0)` — Factory objective unreachable from start P1 (0,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(7,1)` — Town objective unreachable from start P1 (0,2) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (1,2) Water -> Bridge (the only Water on the cheapest P1->(3,1) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  M  P  W  ~  M <F> P 
   ~  W  W <F> ~  P  P <T>
[1] B  P  W  ~  ~  P  P 
   ~  P  P  ~  ~  M  P  P 
 W  W  M <T> W  P  W  P 
   M  P  P  P  P  M [2] W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 1 of 4.
