---
title: "Fill, then smooth"
date: 2026-12-23
---

Five months withheld from the temperature record come back by interpolation, the twelve calendar-month means take the seasonal cycle out, and a thirteen-month mean leaves the drift: 0.30 ℃ largest fill error, -0.5 ℃ in the 1980s against +0.5 ℃ in the 2010s.

<img src="/example/smooth_series.png" alt="Fill, then smooth"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Monthly precipitation and temperature of Luoyang, 1981-2022. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Fill the gaps in a monthly temperature record, then smooth it into a trend.

The record runs from 1981 to 2022 at Luoyang. `math.prepro.fill_nodata` puts the
missing months back along the time axis, the twelve calendar-month means then take
the seasonal cycle out, and `math.smooth.moving_average` averages thirteen months
of what is left, so only the year-to-year drift stays in the line.
"""

from gma import math as gmath

import matplotlib.pyplot as plt
import numpy as np

# 0. The monthly record: year, month, precipitation, temperature
raw = np.loadtxt('examples/data/luoyang_climate.csv', delimiter = ',', skiprows = 2)
years = raw[:, 0] + (raw[:, 1] - 0.5) / 12
truth = raw[:, 3]

# 1. Withhold five months of the record
gaps = [48, 104, 188, 356, 447]
broken = truth.copy()
broken[gaps] = np.nan

# 2. Fill them by interpolating along the time axis
filled = gmath.prepro.fill_nodata(broken, method = 'pchip')
err = np.abs(filled[gaps] - truth[gaps]).max()

# 3. Take the seasonal cycle out: every month against its own calendar mean
monthly = filled.reshape(-1, 12)
anomaly = (monthly - monthly.mean(axis = 0)).ravel()

# 4. Smooth thirteen months of the anomaly: the noise goes, the drift stays
drift = gmath.smooth.moving_average(anomaly, window_size = 13)
early, late = drift[:120].mean(), drift[-120:].mean()

# 5. Typographic scale of the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7
plt.rcParams['axes.edgecolor'] = '#2F3742'
plt.rcParams['axes.linewidth'] = 0.8

# 6. Two panels on one time axis: the record, and its smoothed anomaly
fig = plt.figure(figsize = (10.4, 5.8), dpi = 300)
ax1 = fig.add_axes((0.085, 0.560, 0.880, 0.365))
ax2 = fig.add_axes((0.085, 0.110, 0.880, 0.365))

# 6.1 The monthly means, with the five months that were put back
ax1.plot(years, broken, color = '#5B6672', linewidth = 0.6)
ax1.plot(years[gaps], filled[gaps], ls = 'none', marker = 'o', markersize = 3.6,
         markerfacecolor = 'none', markeredgecolor = '#C0392B', markeredgewidth = 0.9)
ax1.set_ylabel('Temperature (℃)')
ax1.set_title(f'Monthly means, five gaps filled along the time axis, '
              f'largest error {err:.2f} ℃', loc = 'left')

# 6.2 The anomaly and its thirteen-month mean
ax2.axhline(0, color = '#9AA4AE', linewidth = 0.7)
ax2.plot(years, anomaly, color = '#B7C0C9', linewidth = 0.6)
ax2.plot(years, drift, color = '#1F4E79', linewidth = 1.2)
ax2.set_ylabel('Anomaly (℃)')
ax2.set_xlabel('Year')
ax2.set_title(f'Thirteen-month mean of the anomaly, '
              f'{early:+.1f} ℃ in the 1980s against {late:+.1f} ℃ in the 2010s',
              loc = 'left')

# 7. One shared time axis, a light grid under both panels
for ax in (ax1, ax2):
    ax.set_xlim(1981, 2023)
    ax.set_xticks(np.arange(1985, 2025, 5))
    ax.grid(axis = 'y', color = '#DCDCDC', linewidth = 0.5)
    ax.set_axisbelow(True)

ax1.tick_params(axis = 'x', labelbottom = False)

# 8. Save
fig.savefig('examples/figures/smooth_series.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/smooth_series.py
```

## Related

[`math` guide](/docs/UserGuide/math/smooth/) · [Style lab](/docs/Example/style_lab.html)
