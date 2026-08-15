# Scenario layout — seed 2

Rules source: `kb\rules.md`

## As generated
```
 P  P  P  P  P  M  M  P 
   P  W  P  W  P  W  M  P 
 P [1] P <F> W  P <T> P 
   ~  P  ~  P <T> W  P [2]
 ~  ~ <F> ~  ~  ~  ~  ~ 
   P  ~  ~  P  ~  W  ~  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

## Evaluate / refine trace

### Pass 0 — FAIL
- **R-PACE-01** (layer 2) at `(2,4)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(3,2)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,3)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (2,4) (3,3) Factory -> Factory at (3,3) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 1 — FAIL
- **R-PACE-01** (layer 2) at `(3,2)` — Factory costs 2 MP from nearest start P1, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-01** (layer 2) at `(6,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,3)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (3,2) (3,1) Factory -> Factory at (3,1) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 2 — FAIL
- **R-PACE-01** (layer 2) at `(6,2)` — Town costs 2 MP from nearest start P2, below the MIN_OBJECTIVE_COST floor of 3 — taken on turn 1 unopposed
- **R-PACE-02** (layer 2) at `(4,3)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-01 move-objective: (6,2) (5,2) Town -> Town at (5,2) (pushed from 2 MP to 3 MP off the nearest start)`

### Pass 3 — FAIL
- **R-PACE-02** (layer 2) at `(4,3)` — the most distant objective costs only 4 MP from its nearest start; FAR_OBJECTIVE_COST requires at least 5 — every objective is a short walk

Refiner: `R-PACE-02 move-objective: (4,3) (5,0) Town -> Town at (5,0) (most distant objective moved from 4 MP to 5 MP off the nearest start)`

### Pass 4 — PASS
All six rules satisfied.

## Outcome — ACCEPTED

```
 P  P  P  P  P <T> M  P 
   P  W  P <F> P  W  M  P 
 P [1] P  P  W <T> P  P 
   ~  P  ~ <F> P  W  P [2]
 ~  ~  P  ~  ~  ~  ~  ~ 
   P  ~  ~  P  ~  W  ~  W 
B=Bridge  F=Factory  M=Mountains  P=Plains  T=Town  ~=Water  W=Woods
```

Refine passes used: 4 of 4.
