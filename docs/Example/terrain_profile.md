---
title: "A profile across the relief"
date: 2026-12-23
---

One row of the DEM turned into a west-east profile under the map it was cut from, so the transect line and the curve stay on the same sheet.

<img src="/example/terrain_profile.png" alt="A profile across the relief"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Copernicus 30 m DEM of the prefecture. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""A west-east elevation transect through the middle of the map frame.

The profile is one row of the prepared DEM, so it runs in the projected
coordinates of the raster: every cell is a fixed step of the grid.
"""

from gma import gio, smc
from gma.carto import plot, inres

import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. Read the DEM and the boundary, then take one row at the vertical centre
dem = gio.open_raster('examples/data/luoyang_dem.tif')
bnd = gio.open_vector('examples/data/luoyang.gpkg')
grid = dem.to_numpy()[0]
row = grid.shape[0] // 2

# 0.1 The cell size is the step of the transect, in kilometres
cellsize = dem.geo_transform[1] / 1000
distance = np.arange(grid.shape[1]) * cellsize
profile = grid[row]

# 0.2 The latitude of that row, for the dashed line on the map
row_y = dem.bounds[3] + (row + 0.5) * dem.geo_transform[5]
lon0, lat0 = smc.query.coord_transform([(dem.bounds[0], row_y)], in_crs = dem.crs,
                                       out_crs = 'EPSG:4326')[0]
lon1, lat1 = smc.query.coord_transform([(dem.bounds[2], row_y)], in_crs = dem.crs,
                                       out_crs = 'EPSG:4326')[0]

# 1. The lowest point of the transect is the valley floor
low = np.argmin(profile)

# 2. Two panels: where the transect sits on the map, and what it reads
fig = plt.figure(figsize = (8.6, 7.2), dpi = 300)
ax_map = fig.add_axes((0.05, 0.365, 0.62, 0.581))
ax_prf = fig.add_axes((0.05, 0.060, 0.90, 0.240))

# 2.1 The map panel
mf = plot.MapFrame(ax = ax_map, bounds = bnd.bounds)
ol1 = mf.set_border(linewidths = 0.9)
ml1 = mf.add_raster(dem, cmap = 'YlOrBr')
ml2 = mf.add_vector(bnd, facecolors = 'none',
                    edgecolors = '#2F3742', linewidths = 0.9)

# 2.2 The transect itself, drawn at the latitude the row is taken from
line = ax_map.plot([bnd.bounds[0], bnd.bounds[2]], [lat0, lat1], color = '#B03A2E',
                   linewidth = 1.4, ls = (0, (7, 3)))

gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                       lat_range = [34, 34.5, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
ol2 = gtl.set_outline(linewidths = 0.5)
tk = gtl.set_ticks(linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels(decimals = 1, size = 8)
lgd = ml1.add_legend(loc = (1.06, 0.18), xsize = 0.028, ysize = 0.52,
                     title = 'Elevation (m)')
arw = inres.Composs.Arrow()
arw_ = mf.add_appearance(arw, loc = (0.10, 0.76), size = 0.05,
                         text_prop_label = {'fontsize': 8})

# 2.3 The profile panel
ax_prf.fill_between(distance, profile.min() - 40, profile, color = '#E6C79C',
                    edgecolor = 'none')
ax_prf.plot(distance, profile, color = '#6B4A22', linewidth = 0.9)
ax_prf.plot([distance[low]], [profile[low]], marker = 'v', markersize = 5,
            color = '#B03A2E')
ax_prf.annotate(f'Valley floor, {profile[low]:.0f} m at {distance[low]:.0f} km',
                xy = (distance[low], profile[low]),
                xytext = (-34, 30), textcoords = 'offset points',
                fontsize = 8, color = '#B03A2E',
                arrowprops = dict(arrowstyle = '-', color = '#B03A2E', linewidth = 0.7))
ax_prf.set_xlim(distance.min(), distance.max())
ax_prf.set_ylim(profile.min() - 40, profile.max() + 80)
ax_prf.set_xlabel('Distance along the transect (km)', fontsize = 9)
ax_prf.set_ylabel('Elevation (m)', fontsize = 9)
ax_prf.set_title('West-east transect through the centre of the frame',
                 loc = 'left', fontsize = 9.5, pad = 6)
ax_prf.grid(axis = 'y', ls = (6, (6, 6)), linewidth = 0.5, color = 'gray')
ax_prf.set_axisbelow(True)
for side in ['top', 'right']:
    ax_prf.spines[side].set_visible(False)
for side in ['bottom', 'left']:
    ax_prf.spines[side].set_linewidth(0.8)

# 3. Save
fig.savefig('examples/figures/terrain_profile.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/terrain_profile.py
```

## Related

[`etools` guide](/docs/UserGuide/etools/) · [Style lab](/docs/Example/style_lab.html)
