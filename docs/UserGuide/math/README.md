---
title: Contents
date: 2026-12-20
---

`gma.math` works on arrays rather than on files. It corrects values, stretches them into a display range, smooths a series, aggregates an array by a window, fills gaps, and scores a prediction against measurements. Every function takes a numpy array, or anything that reads as one, and returns an array of the same shape, so a raster band, a plain list and a 2-D grid all go through the same call.

|Item|Type|Description|
|---|---|---|
|[math.correction.gamma](/docs/UserGuide/math/correction/gamma.html)|function|Gamma transform.|
|[math.correction.log](/docs/UserGuide/math/correction/log.html)|function|Logarithmic transformation.|
|[math.correction.sigmoid](/docs/UserGuide/math/correction/sigmoid.html)|function|S-shaped curve transform.|
|[math.evaluation.RMSE](/docs/UserGuide/math/evaluation/RMSE.html)|function|Root mean square error.|
|[math.evaluation.NRMSE](/docs/UserGuide/math/evaluation/NRMSE.html)|function|Normalized root mean square error.|
|[math.evaluation.MAE](/docs/UserGuide/math/evaluation/MAE.html)|function|Mean absolute error.|
|[math.evaluation.R2](/docs/UserGuide/math/evaluation/R2.html)|function|Coefficient of determination.|
|[math.evaluation.D](/docs/UserGuide/math/evaluation/D.html)|function|Index of agreement.|
|[math.evaluation.corrcoef](/docs/UserGuide/math/evaluation/corrcoef.html)|function|Correlation coefficient and significance.|
|[math.kernel.aggregate](/docs/UserGuide/math/kernel/aggregate.html)|function|Aggregate an array by non-overlapping windows.|
|[math.prepro.fill_nodata](/docs/UserGuide/math/prepro/fill_nodata.html)|function|Interpolate missing or abnormal values.|
|[math.prepro.to_numeric_array](/docs/UserGuide/math/prepro/to_numeric_array.html)|function|Force the input into a numeric array, unconvertible values become nan.|
|[math.smooth.moving_average](/docs/UserGuide/math/smooth/moving_average.html)|function|Smoothing by moving average.|
|[math.smooth.savitzky_golay](/docs/UserGuide/math/smooth/savitzky_golay.html)|function|Smoothing by the Savitzky-Golay filter.|
|[math.stretch.hist_equalize](/docs/UserGuide/math/stretch/hist_equalize.html)|function|Non-linear contrast stretch over the bit depth range.|
|[math.stretch.max_min](/docs/UserGuide/math/stretch/max_min.html)|function|Linear stretch between two endpoints.|
|[math.stretch.percentage](/docs/UserGuide/math/stretch/percentage.html)|function|Clip to a percentage interval, then stretch it to a range.|
|[math.stretch.std](/docs/UserGuide/math/stretch/std.html)|function|Standard deviation stretch.|

## Example

```python
import numpy as np
from gma import math

# Fill the gaps of a series
gappy = np.array([1., np.nan, 3., np.nan, 5.])
filled = math.prepro.fill_nodata(gappy)
print(filled)

# Shrink an array by a 2x2 mean
ar = np.arange(36.).reshape(6, 6)
mean = math.kernel.aggregate(ar, 2, method='Mean')
print(mean.round(1))

# Stretch a 0-1 ramp into the 0-255 range
st = math.stretch.max_min(ar / 35, 0, 255)
print(st.shape, st.dtype, int(st.max()))

# Smooth a jumpy series
raw = np.array([1., 5., 2., 8., 3., 9.])
print(math.smooth.moving_average(raw, 3).round(2))

# Compare a prediction against the truth
obs = np.array([1., 2., 3., 4.])
pre = np.array([1.1, 1.9, 3.2, 3.8])
rm = math.evaluation.RMSE(obs, pre)
r2 = math.evaluation.R2(obs, pre)
print(round(float(rm), 3), round(float(r2), 3))
```

```text
[1. 2. 3. 4. 5.]
[[ 3.5  5.5  7.5]
 [15.5 17.5 19.5]
 [27.5 29.5 31.5]]
(6, 6) float64 255
[2.17 2.67 5.   4.33 6.67 7.17]
0.158 0.98
```
