---
title: "Relief by county"
date: 2026-12-23
---

Zonal statistics pull mean elevation and mean slope out of the DEM for all fourteen counties, then a ranked bar chart puts the mountain county and the city side by side.

<img src="/example/county_relief.png" alt="Relief by county"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Copernicus 30 m DEM, county boundaries of Henan. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Mean elevation and slope of every county, ranked side by side.

Both statistics come from `smc.extraction.zonal_statistics`, which reads the
county polygons and the raster pair prepared for this example.
"""

from gma import gio, smc

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The two rasters share the county polygons as the zonal unit
dem = gio.open_raster('examples/data/luoyang_dem.tif')
slope = gio.open_raster('examples/data/luoyang_slope.tif')
county = gio.open_vector('examples/data/luoyang_counties.gpkg')

# 1. One mean value per county, in the row order of the layer
elev = np.asarray(smc.extraction.zonal_statistics(county, dem, agg_fun = np.mean))
slop = np.asarray(smc.extraction.zonal_statistics(county, slope, agg_fun = np.mean))
names = [ft.fields['ENG_NAME'] for ft in county]

# 2. Sort from the lowest county to the highest
order = np.argsort(elev[:, 0])
ranked = elev[order, 0]
degrees = slop[order, 0]
labels = [names[i] for i in order]

# 3. One bar per county, colours follow the elevation itself
fig, ax = plt.subplots(figsize = (7.6, 5.8), dpi = 300)
span = (ranked - ranked.min()) / (ranked.max() - ranked.min()) * 0.75 + 0.2
colors = plt.get_cmap('YlOrBr')(span)
ax.barh(np.arange(len(ranked)), ranked, color = colors,
        edgecolor = '#6B4A22', linewidth = 0.6, height = 0.68)

# 3.1 Elevation at the end of its own bar, slope in one column on the right
column = ranked.max() * 1.18
for i in range(len(ranked)):
    ax.text(ranked[i] + ranked.max() * 0.012, i, f'{ranked[i]:.0f} m', va = 'center',
            ha = 'left', color = '#6B4A22')
    ax.text(column, i, f'{degrees[i]:.1f}$\\degree$', va = 'center', ha = 'left',
            color = '#6B4A22')

# 3.2 The right column carries its own heading
ax.text(column, len(ranked) - 0.35, 'Mean slope', color = '#6B4A22',
        ha = 'left', va = 'bottom')

# 4. Axes
ax.set_yticks(np.arange(len(ranked)), labels)
ax.set_xlabel('Mean elevation (m)')
ax.set_xlim(0, ranked.max() * 1.33)
ax.set_ylim(-0.7, len(ranked) - 0.2)
ax.set_title('County relief, mean elevation and mean slope', loc = 'left')
ax.grid(axis = 'x', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
ax.set_axisbelow(True)
for side in ['top', 'right']:
    ax.spines[side].set_visible(False)
for side in ['bottom', 'left']:
    ax.spines[side].set_linewidth(0.8)
fig.tight_layout()

# 5. Save
fig.savefig('examples/figures/county_relief.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/county_relief.py
```

## Related

[`etools` guide](/docs/UserGuide/etools/) · [Style lab](/docs/Example/style_lab.html)
