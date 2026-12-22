---
title: "Scoring two smoothers"
date: 2026-12-23
---

Two smoothings of the same record measured with RMSE, MAE, R2 and the correlation coefficient: what each filter costs against the observation.

<img src="/example/model_skill.png" alt="Scoring two smoothers"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD11A2 monthly LST composite, 53 dates from 2000 to 2020. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Scoring two smoothers against the untouched series.

`math.evaluation` answers how far a fit has moved from the observation: the same
LST record is smoothed twice, then both results are measured with RMSE, MAE, R2
and the correlation coefficient.
"""

from gma import gio, math as gm

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The monthly record, one value per composite
lst = gio.open_raster('examples/data/luoyang_lst.tif')
stack = lst.to_numpy()
valid = stack != lst.nodata
count = valid.sum(axis = (1, 2))
series = np.where(count > 0, (stack * valid).sum(axis = (1, 2)) / np.maximum(count, 1), np.nan)
months = np.arange(1, series.size + 1)

# 1. Two smoothers over the same series
moving = gm.smooth.moving_average(series, window_size = 3)
savitzky = gm.smooth.savitzky_golay(series, window_size = 7, polyorder = 2)

# 2. Four scores for each of them
names = ['Moving average 3', 'Savitzky-Golay 7']
scores = []
for pred in (moving, savitzky):
    scores.append((gm.evaluation.RMSE(series, pred), gm.evaluation.MAE(series, pred),
                   gm.evaluation.R2(series, pred), gm.evaluation.corrcoef(series, pred)))

# 3. Two panels: the fit, then its score
fig = plt.figure(figsize = (12.2, 4.6), dpi = 300)

ax1 = fig.add_axes((0.055, 0.155, 0.545, 0.685))
ax1.plot(months, series, color = '#ADB5BD', linewidth = 1.0, label = 'Composite')
ax1.plot(months, moving, color = '#2166AC', linewidth = 1.4, label = names[0])
ax1.plot(months, savitzky, color = '#B03A2E', linewidth = 1.4, ls = '--', label = names[1])
ax1.set_xlabel('Composite index')
ax1.set_ylabel('LST (\u2103)')
ax1.set_title('Two smoothers over the same record', pad = 30)
ax1.legend(ncol = 3, loc = 'lower left', bbox_to_anchor = (0, 1.005), frameon = False,
           handlelength = 2.0, columnspacing = 1.6)

ax2 = fig.add_axes((0.715, 0.155, 0.250, 0.685))
width = 0.36
ax2.bar(np.arange(2) - width / 2, [s[0] for s in scores], width = width,
        color = '#2166AC', label = 'RMSE', edgecolor = 'white', linewidth = 0.5)
ax2.bar(np.arange(2) + width / 2, [s[1] for s in scores], width = width,
        color = '#B03A2E', label = 'MAE', edgecolor = 'white', linewidth = 0.5)
ax2.set_xticks(range(2))
ax2.set_xticklabels(['Moving average', 'Savitzky-Golay'])
ax2.set_ylabel('RMSE and MAE (K)')
ax2.set_title('Error against the composite', pad = 30)
ax2.set_ylim(0, max(max(s[0], s[1]) for s in scores) * 1.55)
ax2.legend(loc = 'upper right', frameon = True, edgecolor = '#C9CED6', facecolor = 'white')

for i, s in enumerate(scores):
    ax2.text(i, max(s[0], s[1]) * 1.05, f'R2 {s[2]:.3f}\nr {s[3].value:.3f}',
             ha = 'center', va = 'bottom', fontsize = 7.5, color = '#212529')

for ax in (ax1, ax2):
    ax.grid(axis = 'y', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
    ax.set_axisbelow(True)
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_linewidth(0.8)

# 4. Save
fig.savefig('examples/figures/model_skill.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/model_skill.py
```

## Related

[`math` guide](/docs/UserGuide/math/evaluation/) · [Style lab](/docs/Example/style_lab.html)
