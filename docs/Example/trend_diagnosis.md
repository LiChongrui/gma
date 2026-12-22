---
title: "Trend diagnosis on a series"
date: 2026-12-23
---

A monthly anomaly series through Mann-Kendall and Sen slope: the slope with its confidence band on one panel, the sequential UF and UB statistics on the other.

<img src="/example/trend_diagnosis.png" alt="Trend diagnosis on a series"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD11A2 monthly LST composite, 53 dates from 2000 to 2020. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Trend and change point of the Luoyang temperature series.

The seasonal cycle is removed first, then `climet.diagnosis` tests what is left:
the Mann-Kendall mutation test for a change point, and the Sen slope for the
direction and size of the trend.
"""

from gma import gio, climet

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The 53 monthly composites and their month labels
lst = gio.open_raster('examples/data/luoyang_lst.tif')
stack = lst.to_numpy()
stamps = open('examples/data/luoyang_lst.txt').read().split()
months = np.array([int(stamp[-2:]) for stamp in stamps])

# 1. Mean of the valid pixels of every composite
values = np.where(stack == lst.nodata, np.nan, stack)
series = np.nanmean(values.reshape(values.shape[0], -1), axis = 1)

# 2. Remove the mean of each calendar month, the anomaly series is what is left
climate = np.array([np.mean(series[months == month]) for month in months])
anomaly = series - climate

# 3. The mutation test and the slope of the anomaly series
test = climet.diagnosis.MannKendall(anomaly)
slope = climet.diagnosis.SenSlope(anomaly)

# 4. Two panels: the anomaly series, and the two Mann-Kendall curves
fig, axes = plt.subplots(nrows = 1, ncols = 2, figsize = (11.6, 4.4), dpi = 300,
                         gridspec_kw = {'width_ratios': [1.4, 1.0]})
x = np.arange(1, len(anomaly) + 1)

ax = axes[0]
ax.axhline(0, color = 'gray', linewidth = 0.7)
ax.plot(x, anomaly, color = 'gray', linewidth = 0.8, marker = 'o', markersize = 2,
        label = 'Anomaly')
ax.plot(x, slope.slope * x + np.mean(anomaly), color = '#B03A2E', linewidth = 1.4,
        label = f'Sen slope, {slope.slope:+.3f} K per composite')
ax.set_xlabel('Monthly composite, 2000-12 to 2020')
ax.set_ylabel('Temperature anomaly (K)')
ax.set_title('Anomaly series of the prefecture mean', loc = 'left')
ax.legend(frameon = True, edgecolor = '#C9CED6', facecolor = 'white', loc = 'lower right')

ax = axes[1]
ax.plot(x, test.UFk, color = '#1D3557', linewidth = 1.2, label = 'UF')
ax.plot(x, test.UBk, color = '#E76F51', linewidth = 1.2, ls = '--', label = 'UB')
ax.axhline(1.96, color = 'gray', linewidth = 0.7, ls = ':')
ax.axhline(-1.96, color = 'gray', linewidth = 0.7, ls = ':')
ax.set_xlabel('Monthly composite, 2000-12 to 2020')
ax.set_ylabel('Mann-Kendall statistic')
ax.set_title('Mutation test at the 0.05 level', loc = 'left')
ax.set_ylim(min(test.UFk.min(), test.UBk.min()) - 0.35,
            max(test.UFk.max(), test.UBk.max()) + 0.75)
ax.legend(frameon = True, edgecolor = '#C9CED6', facecolor = 'white', ncol = 2,
          loc = 'upper right')

# 5. One shared style for both panels
for ax in axes:
    ax.grid(axis = 'y', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
    ax.set_axisbelow(True)
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_linewidth(0.8)
fig.tight_layout()

# 6. Save
fig.savefig('examples/figures/trend_diagnosis.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/trend_diagnosis.py
```

## Related

[`climet` guide](/docs/UserGuide/climet/diagnosis/) · [Style lab](/docs/Example/style_lab.html)
