---
title: "Astronomical radiation"
date: 2026-12-23
---

Extraterrestrial radiation and day length for a whole year at three latitudes through the prefecture, the curve every radiation model starts from.

<img src="/example/astronomical_radiation.png" alt="Astronomical radiation"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Coordinates only: latitude and day of year. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Extraterrestrial radiation and day length through the year over Luoyang.

Both curves come from `climet.astronomy` and depend only on the day of the year
and the latitude, so the three lines bracket the prefecture from 34°N to 35°N.
"""

from gma import climet

import matplotlib.pyplot as plt
import numpy as np

# 0. Day of the year and the latitudinal span of the prefecture
days = np.arange(1, 366)
lats = [34.0, 34.6, 35.0]
colors = ['#F4A261', '#E76F51', '#8B2E1F']

# 0.1 Months sit on the mid day of each month
month_days = np.cumsum([15, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30])
month_labels = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']

# 1. Extraterrestrial radiation, MJ m-2 d-1
ra = {lat: np.array([climet.astronomy.solar_radiation_flux_oa(day = day, lat = [lat])[0][0]
                     for day in days]) for lat in lats}

# 2. Day length in hours
dl = {lat: np.array([climet.astronomy.day_light_hours(day = day, lat = [lat])[0][0]
                     for day in days]) for lat in lats}

# 3. Two panels, one for each quantity
fig, axes = plt.subplots(nrows = 1, ncols = 2, figsize = (11.4, 4.2), dpi = 300,
                         sharex = True)

for ax, data, ylabel, title in [
        (axes[0], ra, 'Ra (MJ m$^{-2}$ d$^{-1}$)', 'Extraterrestrial radiation'),
        (axes[1], dl, 'Day length (h)', 'Day length')]:
    for lat, color in zip(lats, colors):
        ax.plot(days, data[lat], color = color, linewidth = 1.6,
                label = f'{lat:.1f}$\\degree$N')
    ax.set_title(title, loc = 'left', fontsize = 10)
    ax.set_ylabel(ylabel, fontsize = 9)
    ax.set_xticks(month_days, month_labels, fontsize = 8)
    ax.set_xlim(1, 365)
    ax.tick_params(labelsize = 8)
    ax.grid(ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_linewidth(0.8)

# 3.1 Mark the two solstices on the radiation panel
for day, tag in [(172, 'Summer solstice'), (355, 'Winter solstice')]:
    axes[0].axvline(day, color = 'gray', linewidth = 0.6, ls = ':')
    axes[0].annotate(tag, xy = (day, axes[0].get_ylim()[1]),
                     xytext = (4, -10), textcoords = 'offset points',
                     fontsize = 7, color = 'gray')

axes[0].legend(frameon = False, fontsize = 8, loc = 'lower center', ncol = 3)
fig.tight_layout()

# 4. Save
fig.savefig('examples/figures/astronomical_radiation.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/astronomical_radiation.py
```

## Related

[`climet` guide](/docs/UserGuide/climet/astronomy/) · [Style lab](/docs/Example/style_lab.html)
