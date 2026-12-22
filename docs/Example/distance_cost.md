---
title: "Distance under the wrong frame"
date: 2026-12-23
---

The same station pairs measured in degrees, in Web Mercator and on the ellipsoid, with the Mercator error drawn against latitude: roughly a fifth too long, and worse the further north.

<img src="/example/distance_cost.png" alt="Distance under the wrong frame"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Station list of the Henan meteorological network. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""How far every weather station is from the city station, in three systems.

`Geometry.distance` returns the length of the shortest line between two shapes,
but its unit is the unit of the coordinate system it is measured in. Comparing
three systems on the same pairs of points shows why the projection matters.
"""

from gma import gio, crs

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The station layer and the local Albers of this example
station = gio.open_vector('examples/data/luoyang_stations.gpkg')
albers = crs.ProjectedCoordinateSystem(
    proj_method = crs.ProjMethods.AlbersConicEqualArea(
        longitude_of_center = 112, standard_parallel_1 = 33, standard_parallel_2 = 35))

# 1. The city station is the origin of every pair
lon = np.array([ft.fields['经度_度'] for ft in station])
lat = np.array([ft.fields['纬度_度'] for ft in station])
code = [ft.fields['区站号'] for ft in station]
origin = int(np.argmin(np.abs(lon - 112.45) + np.abs(lat - 34.62)))

# 2. One distance set per coordinate system
systems = [('Local Albers', station.to_crs(albers)),
           ('Web Mercator', station.to_crs('EPSG:3857'))]
km = {}
for name, layer in systems:
    origin_geom = layer[origin].geom
    km[name] = np.array([ft.geom.distance(origin_geom) for ft in layer]) / 1000

# 3. Rank the stations by their true distance
others = [i for i in range(len(station)) if i != origin]
order = sorted(others, key = lambda i: km['Local Albers'][i])
labels = [f'{code[i]}' for i in order]
colors = ['#457B9D', '#F4A261']

# 4. Two panels: the distances themselves, and the error of each system
fig, axes = plt.subplots(nrows = 1, ncols = 2, figsize = (10.6, 4.2), dpi = 300,
                         gridspec_kw = {'width_ratios': [1.25, 1.0]})

ax = axes[0]
base = np.arange(len(order))
for k, name in enumerate(km):
    ax.barh(base + (k - 0.5) * 0.36, [km[name][i] for i in order], height = 0.34,
            color = colors[k], edgecolor = 'white', linewidth = 0.5, label = name)
ax.set_yticks(base, labels)
ax.set_ylabel('Station number')
ax.set_xlabel('Distance from the city station (km)')
ax.set_title('Straight-line distance to the six other stations', loc = 'left')
ax.legend(frameon = False, loc = 'upper right')
ax.invert_yaxis()

ax = axes[1]
error = np.array([(km['Web Mercator'][i] - km['Local Albers'][i])
                  / km['Local Albers'][i] * 100 for i in order])
ax.plot(error, base, marker = 'o', markersize = 4.5, color = '#B03A2E', ls = 'none')
ax.axvline(error.mean(), color = 'gray', linewidth = 0.8, ls = '--')
ax.text(error.mean() + 0.03, -0.55, f'mean {error.mean():.1f}%',
        color = 'gray', va = 'center')
ax.set_yticks(base, labels)
ax.set_xlabel('Web Mercator error against Albers (%)')
ax.set_title('Error of the web projection', loc = 'left')
ax.invert_yaxis()
ax.set_xlim(error.min() - 0.30, error.max() + 0.45)
ax.set_ylim(len(order) - 0.5, -0.95)

# 5. One shared style for both panels
for ax in axes:
    ax.grid(axis = 'x', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
    ax.set_axisbelow(True)
    for side in ['top', 'right']:
        ax.spines[side].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_linewidth(0.8)
fig.tight_layout(w_pad = 2.0)

# 6. Save
fig.savefig('examples/figures/distance_cost.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/distance_cost.py
```

## Related

[`crs` guide](/docs/UserGuide/crs/) · [Style lab](/docs/Example/style_lab.html)
