---
title:  Release Notes
date: 2026-12-21
---

> <Xicons icon="new" /> **New**, <Xicons icon="enhancement" /> **Enhancement**, <Xicons icon="fix" /> **Fix**, <Xicons icon="removal" /> **Removal**, <Xicons icon="issues" /> **Known Issues** 

## gma 3.0.6

- <Xicons icon="new" /> `carto` gained graded rendering, filling a layer by quantile, equal, Jenks or unique classes of a field. Labels can push one another apart with `avoid = True`, and graticules and appearances now stack instead of replacing the previous call.

- <Xicons icon="new" /> `climet` gained the `GLO` distribution, the generalized logistic of Hosking, usable wherever a distribution name is accepted.

- <Xicons icon="enhancement" /> `smc.interp` treats a geographic CRS as a sphere in `b_spline`, and `natural_neighbor` takes `bounds`. The neighbour count is renamed from `search_radius` to `n_neighbors` on `idw`, `rbf` and `kriging`, and the old name is still read with a `DeprecationWarning`.

- <Xicons icon="enhancement" /> `LogLogistic` is renamed `Fisk`, the name its three-parameter form actually has, and kept as an alias. `trend` now defaults to `order = 2`, the same as `Trend`.

- <Xicons icon="fix" /> `SPI` no longer returns `nan` for every series containing zero precipitation, and a fully dry series stays `nan` instead of a misleading `+3.29`.

- <Xicons icon="enhancement" /> Wheels are built from Cythonised sources for CPython 3.12 to 3.15 on Windows x64.

## gma 3.0.5

- <Xicons icon="new" /> `smc.interp.anusplin` performs ANUSPLIN thin-plate spline interpolation in projected and spherical coordinates, with GCV optimisation and support for covariate variables.

- <Xicons icon="enhancement" /> `smc.interp.kriging` was rewritten for speed: ordinary kriging solves in blocks (9.4 to 14.7 times faster), universal kriging became a standard first-order universal kriging (up to 49 times faster), fitting uses `cdist` (9.4 to 11.7 times faster), and the gamma sub-blocks adapt to the sample size (8.6 to 9.2 times faster on large samples).

- <Xicons icon="fix" /> Kriging distance handling and batching were fixed: spherical variogram distances are chord distances in metres through the CRS radius, `predict_xys` concatenates its batches correctly, ordinary kriging no longer trains and predicts asymmetrically under anisotropy, `_get_group_by_xysize_` no longer crashes at the boundary, and the range bound is widened to twice the largest lag.

## gma 3.0.4

- <Xicons icon="new" /> `climet.index` gained six indices: `Standardize` (the common standardization kernel, now exposed), `SPIW`, `MCI`, `EDDI`, `RDI` and `SESR`. `Standardize` returns exactly the SPI values for the same scale and periodicity when the default Gamma distribution is used.

- <Xicons icon="new" /> `climet.diagnosis` gained five functions: `MannKendallTrend` (trend test with optional TFPW / modified pre-whitening), `MultiChangePoint` (binary segmentation with Pettitt splits), `PValue` (permutation p value for Pettitt / Buishand / SNHT), `SenSlope` and `LinearTrend`. `MannKendall` is unchanged: it is the mutation test whose UFk / UBk curves locate a change point, not a trend test.

- <Xicons icon="new" /> `climet.et0` gained `PriestleyTaylor` and `Makkink`, bringing the reference evapotranspiration methods to five.

- <Xicons icon="enhancement" /> The intermediate quantities of `et0` (radiation, psychrometric constant, vapour pressure slope) were pulled into shared private helpers, so the five methods no longer carry their own copies.

- <Xicons icon="enhancement" /> The tie correction of `MannKendallTest` now runs as a sort plus prefix sums instead of a Python loop over columns, about 4.5 times faster on 100 to 1000 columns with bit-identical results.

## gma 3.0.3

- <Xicons icon="fix" /> Fixed various bugs.

## gma 3.0.2

- <Xicons icon="enhancement" /> The `smc.interp` interpolation module has been refactored with improved performance.

## gma 3.0.1

- <Xicons icon="fix" /> Fixed various bugs.

## gma 3.0.0

- <Xicons icon="new" /> Refactoring gma, first version.

---
