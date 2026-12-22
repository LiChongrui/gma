---
title: "Drought indices of the Luoyang record"
date: 2026-12-23
---

Forty-two years of monthly rain through SPI at three and twelve months, then SPEI, which subtracts the Thornthwaite demand first: the short memory of soil moisture on one panel, the long memory of the reservoir on the other.

<img src="/example/climet_index.png" alt="Drought indices of the Luoyang record"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MERRA-2 monthly precipitation and temperature, 1981-2022. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Drought indices of the Luoyang record.

Forty-two years of monthly precipitation and temperature from MERRA-2 go
through `climet.index`: the standardized precipitation index at three and
twelve months, and the standardized precipitation evapotranspiration index,
which first asks `climet.et0` how much water the atmosphere could take.
"""

from gma import climet

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The monthly record, 1981 to 2022
record = np.loadtxt('examples/data/luoyang_climate.csv', delimiter = ',', skiprows = 2)
year, month = record[:, 0].astype(int), record[:, 1].astype(int)
pre, tem = record[:, 2], record[:, 3]

# 1. The short-memory index, three months of rainfall
spi3 = climet.index.SPI(pre, scale = 3)

# 2. The water demand of the same months, then the twelve-month index
pet = climet.et0.Thornthwaite(tem, lat = 34.62, start_year = 1981)
spi12 = climet.index.SPI(pre, scale = 12)
spei12 = climet.index.SPEI(pre, pet, scale = 12)

# 3. One abscissa for both panels, in years
x = np.arange(len(pre)) / 12 + 1981

fig, axes = plt.subplots(nrows = 2, ncols = 1, figsize = (10.4, 6.6), dpi = 300,
                         sharex = True, gridspec_kw = {'height_ratios': [1.0, 1.0]})

# 4. Above: three-month index as bars, dry below zero, wet above
ax = axes[0]
ax.axhline(0, color = 'gray', linewidth = 0.7)
ax.fill_between(x, spi3, 0, where = spi3 < 0, color = '#C1663B', linewidth = 0,
                label = 'Drier than normal')
ax.fill_between(x, spi3, 0, where = spi3 > 0, color = '#3D7EA6', linewidth = 0,
                label = 'Wetter than normal')
for level in (-1, 1):
    ax.axhline(level, color = 'gray', linewidth = 0.7, ls = ':')
ax.set_ylabel('SPI, 3 months')
ax.set_xlim(1980.4, 2023.4)
ax.set_title('Short memory: three-month SPI, thresholds at the +1 and -1 lines', loc = 'left')
ax.legend(frameon = True, edgecolor = '#C9CED6', facecolor = 'white', ncol = 2,
          loc = 'lower right')

# 5. Below: the twelve-month indices, rain alone and rain minus demand
ax = axes[1]
ax.axhline(0, color = 'gray', linewidth = 0.7)
for level in (-1, 1):
    ax.axhline(level, color = 'gray', linewidth = 0.7, ls = ':')
ax.plot(x, spi12, color = '#3D7EA6', linewidth = 1.1, label = 'SPI, 12 months')
ax.plot(x, spei12, color = '#B03A2E', linewidth = 1.1, ls = '--',
        label = 'SPEI, 12 months')
ax.set_xlabel('Year')
ax.set_ylabel('Index')
ax.set_title('Long memory: twelve-month SPI and SPEI, thresholds at the +1 and -1 lines', loc = 'left')
ax.legend(frameon = True, edgecolor = '#C9CED6', facecolor = 'white', loc = 'lower right')

# 6. The driest twelve months of the record, marked on the lower panel
driest = int(np.nanargmin(spi12))
ax.annotate(f'Driest window: {year[driest]}-{month[driest]:02d}, SPI12 = {spi12[driest]:.2f}',
            xy = (x[driest], spi12[driest]), xytext = (0.02, 0.06),
            textcoords = 'axes fraction', fontsize = 8,
            arrowprops = dict(arrowstyle = '-', color = 'gray', linewidth = 0.7))

# 7. One shared style for both panels
for ax in axes:
    ax.grid(axis = 'y', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
    ax.set_axisbelow(True)
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_linewidth(0.8)
fig.tight_layout()

# 8. Save
fig.savefig('examples/figures/climet_index.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/climet_index.py
```

## Related

[`climet` guide](/docs/UserGuide/climet/index/) · [Style lab](/docs/Example/style_lab.html)
