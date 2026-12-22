---
title: "Palmer indices and SPEI"
date: 2026-12-23
---

One Palmer water balance gives PDSI, PHDI and the monthly anomaly that drives them; twelve-month SPEI standardises the same rain against the same demand, and the two read at 0.71 on the same forty-two years.

<img src="/example/palmer_drought.png" alt="Palmer indices and SPEI"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MERRA-2 monthly precipitation and temperature, 1981-2022. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""The Palmer indices of Luoyang beside SPEI, on one time axis.

`index.Palmers` runs the water balance of Palmer 1965 once and returns the state
lines with the monthly anomaly that drives them; `index.SPEI` standardises the
same rain against the same demand. Three stacked panels put severity, the
standardised counterpart and the driving anomaly on the same forty-two years.
"""

from gma import climet, math

import matplotlib.pyplot as plt
import numpy as np

# 0. The monthly record, 1981 to 2022, with the demand on the Thornthwaite scale
raw = np.loadtxt('examples/data/luoyang_climate.csv', delimiter = ',', skiprows = 2)
year, month = raw[:, 0].astype(int), raw[:, 1].astype(int)
pre, tem = raw[:, 2], raw[:, 3]
pet = np.asarray(climet.et0.Thornthwaite(tem, lat = 34.62, start_year = 1981))
x = year + (month - 1) / 12.0

# 1. The four Palmer fields of one water balance, and SPEI on the same rain
palmer = climet.index.Palmers(pre, pet, awc = 100)
spei12 = np.asarray(climet.index.SPEI(pre, pet, scale = 12))
both = np.isfinite(palmer.PDSI) & np.isfinite(spei12)
corr = float(np.asarray(math.evaluation.corrcoef(palmer.PDSI[both], spei12[both])).ravel()[0])

# 2. Three stacked panels on one time axis
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig = plt.figure(figsize = (11.4, 7.2), dpi = 300)
ax1 = fig.add_axes((0.070, 0.720, 0.912, 0.215))
ax2 = fig.add_axes((0.070, 0.430, 0.912, 0.215))
ax3 = fig.add_axes((0.070, 0.100, 0.912, 0.215))

# 3. The two state lines, with the class limits of the Palmer scale
ax1.axhline(0, color = '#6B7280', linewidth = 0.7)
for level in (-4, -3, -2, -1, 1, 2, 3, 4):
    ax1.axhline(level, color = '#C9CED6', linewidth = 0.6, ls = (5, (5, 4)))
ax1.plot(x, palmer.PDSI, color = '#B03A2E', linewidth = 1.1, label = 'PDSI')
ax1.plot(x, palmer.PHDI, color = '#3D7EA6', linewidth = 1.0, ls = '--',
         label = 'PHDI')
ax1.set_ylabel('Palmer index')
ax1.set_title('State: PDSI follows the weather, PHDI keeps the water year', loc = 'left')
ax1.legend(loc = 'lower right', fontsize = 7, frameon = False, ncol = 2)

# 4. The driest spell, named where it happens
driest = int(np.nanargmin(palmer.PDSI))
ax1.annotate(f'{year[driest]}-{month[driest]:02d}, PDSI {palmer.PDSI[driest]:.2f}',
             xy = (x[driest], palmer.PDSI[driest]),
             xytext = (0.015, 0.10), textcoords = 'axes fraction',
             fontsize = 7, color = '#B03A2E',
             arrowprops = dict(arrowstyle = '-', color = '#B03A2E',
                               linewidth = 0.7))

# 5. SPEI standardises the same rain against the same demand
ax2.axhline(0, color = '#6B7280', linewidth = 0.7)
ax2.axhline(1, color = '#C9CED6', linewidth = 0.6, ls = (5, (5, 4)))
ax2.axhline(-1, color = '#C9CED6', linewidth = 0.6, ls = (5, (5, 4)))
ax2.plot(x, spei12, color = '#3D6B52', linewidth = 1.1, label = 'SPEI, 12 months')
ax2.set_ylabel('SPEI')
ax2.set_title(f'Standard: twelve-month SPEI, correlated with PDSI at {corr:.2f}',
              loc = 'left')
ax2.legend(loc = 'lower left', fontsize = 7, frameon = False)

# 6. The monthly anomaly that drives the recursion
ax3.bar(x, palmer.Z, width = 1 / 12.2,
        color = np.where(palmer.Z >= 0, '#3D7EA6', '#C1663B'), linewidth = 0)
ax3.axhline(0, color = '#6B7280', linewidth = 0.7)
ax3.set_ylabel('Z')
ax3.set_xlabel('Year')
ax3.set_title('Anomaly: Z flags the month a spell starts or ends', loc = 'left')

# 7. One span and one grid for all three panels, dates named once at the bottom
for ax in (ax1, ax2, ax3):
    ax.set_xlim(x.min() - 0.4, x.max() + 0.4)
    ax.grid(axis = 'y', color = '#EDEFF3', linewidth = 0.6)
    ax.set_axisbelow(True)
    ax.tick_params(labelbottom = ax is ax3)

# 8. Save
fig.savefig('examples/figures/palmer_drought.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/palmer_drought.py
```

## Related

[`climet` guide](/docs/UserGuide/climet/index/) · [Style lab](/docs/Example/style_lab.html)
