---
title: "Reference evapotranspiration, two ways"
date: 2026-12-23
---

Thornthwaite on the monthly mean temperature against Hargreaves on the daily extremes: the seasonal cycle of the demand and the annual total of thirty years, so the gap between a temperature-only and a daily formula is visible.

<img src="/example/climet_et0.png" alt="Reference evapotranspiration, two ways"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MERRA-2 monthly temperature 1981-2022, daily extremes 1993-2022. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Reference evapotranspiration of the Luoyang record, two ways.

`climet.et0` turns the same weather into water demand by different routes:
Thornthwaite needs nothing but the monthly mean temperature, Hargreaves only
the daily maximum and minimum. The two curves are the check that decides which
one a monthly record can support.
"""

from gma import climet

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The monthly record, and the daily one that Hargreaves needs
record = np.loadtxt('examples/data/luoyang_climate.csv', delimiter = ',', skiprows = 2)
year, month = record[:, 0].astype(int), record[:, 1].astype(int)
tem = record[:, 3]

daily = np.loadtxt('examples/data/luoyang_daily.csv', delimiter = ',', skiprows = 2)
day_year, doy = daily[:, 0].astype(int), daily[:, 1].astype(int)
tmax, tmin = daily[:, 2], daily[:, 3]

# 1. Thornthwaite on the monthly mean temperature, mm per month, kept as mm per day
pet_month = climet.et0.Thornthwaite(tem, lat = 34.62, start_year = 1981)
days = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])[month - 1]
thorn = pet_month / days

# 2. Hargreaves on the daily extremes, mm per day
harg = climet.et0.Hargreaves(tmax, tmin, lat = 34.62, start_year = 1993)

# 3. Day of year to month, leap days being dropped from the daily file
month_start = np.array([0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334])
day_month = np.searchsorted(month_start, doy, side = 'right')

# 4. The thirty years the daily record covers
cover = year >= 1993
years = np.arange(1993, 2023)
recent = day_year >= 1993

# 5. Mean daily demand of every calendar month, both routes
climatology = np.zeros((2, 12))
for index in range(12):
    climatology[0, index] = np.mean(thorn[cover & (month == index + 1)])
    climatology[1, index] = np.mean(harg[recent & (day_month == index + 1)])

# 6. Annual totals of the same years
annual = np.zeros((2, len(years)))
for position, value in enumerate(years):
    annual[0, position] = pet_month[year == value].sum()
    annual[1, position] = harg[day_year == value].sum()

fig, axes = plt.subplots(nrows = 1, ncols = 2, figsize = (10.6, 4.5), dpi = 300,
                         gridspec_kw = {'width_ratios': [1.0, 1.35]})

# 7. Left: the seasonal cycle of the two routes
ax = axes[0]
ax.plot(np.arange(1, 13), climatology[0], color = '#B03A2E', linewidth = 1.4,
        marker = 'o', markersize = 3, label = 'Thornthwaite')
ax.plot(np.arange(1, 13), climatology[1], color = '#3D7EA6', linewidth = 1.4,
        marker = 's', markersize = 3, label = 'Hargreaves')
ax.set_xticks(np.arange(1, 13))
ax.set_xlabel('Month')
ax.set_ylabel('ET0 (mm per day)')
ax.set_title('Mean daily demand through the year', loc = 'left')
ax.legend(frameon = True, edgecolor = '#C9CED6', facecolor = 'white', loc = 'upper left')

# 8. Right: the annual total, one pair of bars per year
ax = axes[1]
width = 0.4
ax.bar(years - width / 2, annual[0], width = width, color = '#B03A2E',
       label = 'Thornthwaite')
ax.bar(years + width / 2, annual[1], width = width, color = '#3D7EA6',
       label = 'Hargreaves')
ax.set_xlabel('Year')
ax.set_ylabel('ET0 (mm per year)')
ax.set_title('Annual total, 1993 to 2022', loc = 'left')
ax.set_xlim(years[0] - 0.8, years[-1] + 0.8)
ax.set_xticks(np.arange(1993, 2023, 5))
ax.set_ylim(0, annual.max() * 1.22)
ax.legend(frameon = True, edgecolor = '#C9CED6', facecolor = 'white', ncol = 2,
          loc = 'upper left')

# 9. One shared style for both panels
for ax in axes:
    ax.grid(axis = 'y', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
    ax.set_axisbelow(True)
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_linewidth(0.8)
fig.tight_layout()

# 10. Save
fig.savefig('examples/figures/climet_et0.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/climet_et0.py
```

## Related

[`climet` guide](/docs/UserGuide/climet/et0/) · [Style lab](/docs/Example/style_lab.html)
