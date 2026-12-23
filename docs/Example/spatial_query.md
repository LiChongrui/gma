---
title: "Area and distance"
date: 2026-12-23
---

The ellipsoidal area of every county, the distance matrix of the seven stations, and the same stations carried into the local Albers frame in metres: three questions that never need a raster.

<img src="/example/spatial_query.png" alt="Area and distance"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

County polygons and station list of Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Geodesic queries behind the Luoyang layers: area, distance, reference frame.

`smc.query` works on plain coordinates, so the county polygons give their true
area on the ellipsoid, the seven stations give a distance matrix, and the same
stations show what a change of reference frame does to the numbers.
"""

from gma import gio, crs, smc
from gma.carto import plot, inres

import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm
import numpy as np

# 0. The county polygons and the station table
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
station = gio.open_vector('examples/data/luoyang_stations.gpkg')

numbers = [str(ft.fields['区站号']) for ft in station]

# 1. Ellipsoidal area of every county, in square kilometres
areas = [smc.query.calculate_area(county[i].geom.to_points()[0],
                                  in_crs = 'EPSG:4326', unit = 'square kilometer')
         for i in range(len(county))]

# 2. Great-circle distance between every pair of stations, in kilometres
points = np.array([(ft.fields['经度_度'], ft.fields['纬度_度']) for ft in station])
matrix = np.array([[smc.query.calculate_distance([points[i], points[j]],
                                                in_crs = 'EPSG:4326',
                                                unit = 'kilometer')
                    for j in range(len(points))] for i in range(len(points))])

# 3. The same stations in the local Albers frame, in metres
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)
east_north = smc.query.coord_transform(points, in_crs = 'EPSG:4326', out_crs = proj)

# 4. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig = plt.figure(figsize = (12.6, 5.2), dpi = 300)

# 5. The county map, shaded by the area that was just computed
ax1 = fig.add_axes((0.030, 0.100, 0.400, 0.760))
cmap = plt.get_cmap('YlGnBu')
norm = PowerNorm(0.4, vmin = min(areas), vmax = max(areas))

mf = plot.MapFrame(ax = ax1, crs = proj, bounds = county.bounds)
ol1 = mf.set_border(linewidths = 1.0)
ml1 = mf.add_vector(county, facecolors = [cmap(norm(a)) for a in areas],
                    edgecolors = '#2F3742', linewidths = 0.6)
ml2 = mf.add_vector(station, facecolors = '#B03A2E', edgecolors = 'white',
                    linewidths = 0.5, pointmarkers = 'o', pointsizes = 12)

gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5], lat_range = [34, 34.5, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
ol2 = gtl.set_outline(linewidths = 0.5)
tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels(size = 7, decimals = 1)

arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)

arw_ = mf.add_appearance(arw, loc = (0.09, 0.72), size = 0.07,
                         text_prop_label = {'fontsize': 7})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.2744,
                         text_prop_label = {'fontsize': 7},
                         text_prop_unit = {'fontsize': 7})
ttl1 = ax1.set_title('Geodesic area of the counties, km\u00b2', fontsize = 9, pad = 14)

sm = plt.cm.ScalarMappable(norm = norm, cmap = cmap)
cbar = fig.colorbar(sm, ax = ax1, fraction = 0.030, pad = 0.055)

# 6. The distance matrix of the seven stations
ax2 = fig.add_axes((0.570, 0.190, 0.300, 0.620))
ax2.set_aspect('equal')
ax2.invert_yaxis()
pcm = ax2.pcolormesh(matrix, cmap = 'magma_r', edgecolors = 'white', linewidths = 0.6)
ax2.set_xticks(range(len(numbers)))
ax2.set_yticks(range(len(numbers)))
ax2.set_xticklabels(numbers, rotation = 45, ha = 'right')
ax2.set_yticklabels(numbers)
ttl2 = ax2.set_title('Station to station, km', fontsize = 9, pad = 6)
xlb = ax2.set_xlabel('Station number', fontsize = 8)
ylb = ax2.set_ylabel('Station number', fontsize = 8)

cbar2 = fig.colorbar(pcm, ax = ax2, fraction = 0.040, pad = 0.020)

# 7. One station in metres, which is what the map frame works in
fig.text(0.030, 0.020, f'Station {numbers[0]} in Albers: {east_north[0, 0]:.0f} E, '
                       f'{east_north[0, 1]:.0f} N', fontsize = 8, color = '#6C757D')

# 8. Save
fig.savefig('examples/figures/spatial_query.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/spatial_query.py
```

## Related

[`smc` guide](/docs/UserGuide/smc/query/) · [Style lab](/docs/Example/style_lab.html)
