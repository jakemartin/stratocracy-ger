# Scenario layout — seed 18

Rules source: `kb\rules.md`

## As generated
```
 P  P  W  P  P  P  P <T>
   W  W  P  W  P <T> P  P 
 P  M  P  P  W  M  M  ~ 
   P  P  P  ~  M  ~  ~  W 
 P [1] M <F> ~  ~  ~ [2]
   P  P  ~  ~  ~ <F> ~  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-REACH-01** (layer 1) at `(3,4)` — Factory objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(5,1)` — Town objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(5,5)` — Factory objective unreachable from start P1 (1,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(5,5)` — Factory objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(7,0)` — Town objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (7,2) Water -> Bridge (the only Water on the cheapest P2->(3,4) route; §2.3 makes Bridge the sole land crossing)`

### Pass 1 — FAIL
- **R-REACH-01** (layer 1) at `(5,5)` — Factory objective unreachable from start P1 (1,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)
- **R-REACH-01** (layer 1) at `(5,5)` — Factory objective unreachable from start P2 (7,4) over land-passable terrain (§2.3: Water is closed to land; Bridge is the only crossing)

Refiner: `R-REACH-01 build-bridge: (5,4) Water -> Bridge (the only Water on the cheapest P1->(5,5) route; §2.3 makes Bridge the sole land crossing)`

### Pass 2 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  P  W  P  P  P  P <T>
   W  W  P  W  P <T> P  P 
 P  M  P  P  W  M  M  B 
   P  P  P  ~  M  ~  ~  W 
 P [1] M <F> ~  B  ~ [2]
   P  P  ~  ~  ~ <F> ~  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 2 of 4.
