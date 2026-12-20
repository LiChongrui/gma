# Interpolation benchmark: GMA and external counterparts

## Environment

| Item | Value |
|---|---|
| Python | 3.12.3 |
| Environment | C:\Users\suppe\anaconda3\python.exe |
| gma | 3.0.3 |
| NumPy | 2.4.6 |
| SciPy | 1.18.0 |
| pandas | 2.3.3 |
| MetPy | 1.7.1 |
| PyKrige | 1.7.3 |
| CRS | EPSG:3857 |
| Reference field | sin/cos surface with linear trend |

GMA methods are the benchmark baseline. Each external row is the single closest same-rule implementation (MetPy / SciPy / PyKrige / NumPy) for one GMA method; methods with no valid external counterpart are benchmarked inside GMA only.

## Scenario: small

- Points: 200; target grid: 64 x 64
- Warm-up: 1 run; timed repeats: 3; statistic: median wall time
- Error reference: smooth analytic field at GMA grid-cell centers

### GMA internal performance

| GMA method | Median (ms) | Mean (ms) | RMSE | MAE | Valid ratio | Status |
|---|---:|---:|---:|---:|---:|---|
| b_spline | 0.44 | 0.44 | 1.063 | 0.819 | 1.000 | ok |
| trend | 0.51 | 0.53 | 3.648 | 3.095 | 1.000 | ok |
| nearest | 1.95 | 1.89 | 0.928 | 0.686 | 1.000 | ok |
| idw | 4.45 | 4.44 | 0.695 | 0.500 | 1.000 | ok |
| kriging | 15.38 | 15.46 | 1.153 | 0.909 | 1.000 | ok |
| rbf | 31.88 | 32.44 | 0.145 | 0.073 | 1.000 | ok |
| anusplin | 43.64 | 43.97 | 0.152 | 0.057 | 1.000 | ok |
| natural_neighbor | 13675.58 | 13730.14 | 0.430 | 0.235 | 1.000 | ok |

### External comparison

| GMA method | External method | Equivalence | Median GMA (ms) | Median ext. (ms) | Speed ratio ext./GMA | RMSE GMA | RMSE ext. | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| b_spline | SciPy bisplrep/bisplev | closest equivalent | 0.44 | 0.13 | 0.31 | 1.063 | 3.952 | ok |
| idw | SciPy kNN-IDW | same-rule helper | 4.45 | 3.86 | 0.87 | 0.695 | 0.695 | ok |
| kriging | PyKrige OrdinaryKriging | closest equivalent | 15.38 | 33.54 | 2.18 | 1.153 | 3.333 | ok |
| natural_neighbor | MetPy natural neighbor | exact algorithm family | 13675.58 | 45088.08 | 3.30 | 0.430 | 0.515 | ok |
| nearest | MetPy nearest | exact | 1.95 | 1.31 | 0.67 | 0.928 | 0.928 | ok |
| rbf | SciPy local thin-plate RBF | same-rule helper | 31.88 | 29.84 | 0.94 | 0.145 | 0.145 | ok |
| trend | NumPy polyvander2d + lstsq | closest equivalent | 0.51 | 0.10 | 0.20 | 3.648 | 3.649 | ok |

Summary: fastest GMA method is `b_spline` (0.44 ms); slowest is `natural_neighbor` (13675.58 ms).
 Lowest RMSE among GMA methods is `rbf` (0.145).

## Scenario: medium

- Points: 400; target grid: 96 x 96
- Warm-up: 1 run; timed repeats: 3; statistic: median wall time
- Error reference: smooth analytic field at GMA grid-cell centers

### GMA internal performance

| GMA method | Median (ms) | Mean (ms) | RMSE | MAE | Valid ratio | Status |
|---|---:|---:|---:|---:|---:|---|
| trend | 0.59 | 0.59 | 3.649 | 3.096 | 1.000 | ok |
| b_spline | 0.65 | 0.64 | 1.087 | 0.856 | 1.000 | ok |
| nearest | 3.49 | 3.53 | 0.682 | 0.509 | 1.000 | ok |
| idw | 10.04 | 10.34 | 0.526 | 0.361 | 1.000 | ok |
| kriging | 32.61 | 32.36 | 0.830 | 0.610 | 1.000 | ok |
| rbf | 70.72 | 70.75 | 0.091 | 0.046 | 1.000 | ok |
| anusplin | 89.98 | 87.95 | 0.112 | 0.040 | 1.000 | ok |
| natural_neighbor | 41082.92 | 41542.76 | 0.249 | 0.138 | 1.000 | ok |

### External comparison

| GMA method | External method | Equivalence | Median GMA (ms) | Median ext. (ms) | Speed ratio ext./GMA | RMSE GMA | RMSE ext. | Status |
|---|---|---|---:|---:|---:|---:|---:|---|
| b_spline | SciPy bisplrep/bisplev | closest equivalent | 0.65 | 0.25 | 0.39 | 1.087 | 3.950 | ok |
| idw | SciPy kNN-IDW | same-rule helper | 10.04 | 9.19 | 0.91 | 0.526 | 0.526 | ok |
| kriging | PyKrige OrdinaryKriging | closest equivalent | 32.61 | 151.85 | 4.66 | 0.830 | 4.463 | ok |
| natural_neighbor | MetPy natural neighbor | exact algorithm family | 41082.92 | 103628.80 | 2.52 | 0.249 | 0.270 | ok |
| nearest | MetPy nearest | exact | 3.49 | 2.99 | 0.86 | 0.682 | 0.682 | ok |
| rbf | SciPy local thin-plate RBF | same-rule helper | 70.72 | 68.86 | 0.97 | 0.091 | 0.091 | ok |
| trend | NumPy polyvander2d + lstsq | closest equivalent | 0.59 | 0.69 | 1.16 | 3.649 | 3.653 | ok |

Summary: fastest GMA method is `trend` (0.59 ms); slowest is `natural_neighbor` (41082.92 ms).
 Lowest RMSE among GMA methods is `rbf` (0.091).

## Notes

- `gma` results include grid construction and are timed through the public API.
- External methods are timed on the exact cell centers returned by the paired GMA method.
- One closest same-rule external counterpart per GMA method; non-equivalent implementations are omitted.
- SciPy kNN-IDW and SciPy local thin-plate RBF are same-rule helpers, not separate products.
- The benchmark was executed with the local Anaconda base Python environment.
- ANUSPLIN is benchmarked only when the installed gma exposes `gma.smc.interp.anusplin`.
- Kriging is compared with PyKrige only when PyKrige is importable in the selected environment.
- Errors marked `n/a` indicate the method failed or returned no finite values.
