---
title: "Closing the unsampled months"
date: 2026-12-23
---

Fifty-three composites spread over twenty years put on a continuous monthly axis, once by interpolation and once by the nearest sample.

<img src="/example/fill_gaps.png" alt="Closing the unsampled months"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD11A2 monthly LST composite, 53 dates from 2000 to 2020. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Closing the unsampled months of the LST record.

The archive holds 53 eight-day composites spread over twenty years, so most
months of the record are empty. `math.prepro.fill_nodata` puts the record on a
continuous monthly axis, once by interpolating and once by taking the nearest
sample.
"""

from gma import gio, math as gm

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The composites and the month each one belongs to
lst = gio.open_raster('examples/data/luoyang_lst.tif')
stack = lst.to_numpy()
with open('examples/data/luoyang_lst.txt', encoding = 'utf-8') as f:
    labels = [line.strip() for line in f if line.strip()]

# 1. Year plus a fraction of a year, for every composite
years = np.array([int(s[:4]) + (int(s[5:]) - 0.5) / 12 for s in labels])

# 2. The mean over the valid pixels of every composite
valid = stack != lst.nodata
count = valid.sum(axis = (1, 2))
series = np.where(count > 0, (stack * valid).sum(axis = (1, 2)) / np.maximum(count, 1), np.nan)

# 3. A continuous monthly axis, empty wherever no composite was taken
start = 2000 + 11 / 12
axis = start + np.arange(int(round((years[-1] - start) * 12)) + 1) / 12
sparse = np.full(axis.size, np.nan)
sparse[np.round((years - start) * 12).astype(int)] = series

# 4. Two ways to close the gaps
linear = gm.prepro.fill_nodata(sparse, method = 'linear')
nearest = gm.prepro.fill_nodata(sparse, method = 'nearest')

# 5. One panel: what was sampled, and what the two methods make of it
fig = plt.figure(figsize = (11.2, 4.4), dpi = 300)
ax = fig.add_axes((0.065, 0.155, 0.905, 0.700))

ax.plot(axis, linear, color = '#2166AC', linewidth = 1.1, label = 'Linear')
ax.plot(axis, nearest, color = '#B03A2E', linewidth = 0.9, ls = '--', label = 'Nearest')
ax.plot(years, series, 'o', color = '#212529', markersize = 2.6, label = 'Composite')

ax.set_xlabel('Year')
ax.set_ylabel('LST (℃)')
ax.set_title(f'{series.size} composites on {axis.size} months', loc = 'left', pad = 26)
ax.legend(loc = 'lower left', bbox_to_anchor = (0, 1.005), frameon = False, ncol = 3,
          handlelength = 2.0, columnspacing = 1.8)

ax.grid(axis = 'y', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
ax.set_axisbelow(True)
for side in ['top', 'right']:
    ax.spines[side].set_visible(False)
for side in ['bottom', 'left']:
    ax.spines[side].set_linewidth(0.8)

# 6. Save
fig.savefig('examples/figures/fill_gaps.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/fill_gaps.py
```

## Related

[`math` guide](/docs/UserGuide/math/prepro/) · [Style lab](/docs/Example/style_lab.html)
