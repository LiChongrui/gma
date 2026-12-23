---
title: "Luoyang relief"
date: 2026-12-23
---

The prefecture DEM tinted by elevation in a projection built for Luoyang, with the boundary on top, a five-step graticule, and the compass, scale bar and ramp set at one visual weight.

<img src="/example/luoyang_terrain.png" alt="Luoyang relief"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Copernicus 30 m DEM, Luoyang prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
from gma import gio, crs
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. An Albers projection fitted to Luoyang: 112E, standard parallels 33N/35N
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. Open the DEM and the prefecture boundary
dem = gio.open_raster('examples/data/luoyang_dem.tif')
bnd = gio.open_vector('examples/data/luoyang.gpkg')

# 1.1 Keep the extent in degrees, the map frame takes WGS84 bounds
extent = bnd.bounds

# 2. Create the map frame in the Albers CRS, zoomed to the prefecture
fig = plt.figure(figsize = (10.5, 7.4), dpi = 300)
ax = fig.add_subplot()
mf = plot.MapFrame(ax = ax, crs = proj, bounds = extent)

# 2.1 Set the map frame border
ol1 = mf.set_border(linewidths = 1.0)

# 3. Add the DEM, tinted by elevation
ml1 = mf.add_raster(dem, cmap = 'YlOrBr')

# 3.1 Add the prefecture boundary
ml2 = mf.add_vector(bnd, facecolors = 'none',
                    edgecolors = '#2F3742', linewidths = 0.9)

# 4. Add graticules
gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                       lat_range = [33.5, 34, 34.5, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))

# 4.1 Set the graticule frame border
ol2 = gtl.set_outline(linewidths = 0.5)

# 4.2 Set the graticule ticks and labels on all four sides
tk = gtl.set_ticks(linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels(decimals = 1)

# 5. Add the legend of the elevation
lgd = ml1.add_legend(loc = (1.09, 0.22), xsize = 0.032, ysize = 0.56,
                     title = 'Elevation (m)')

# 6. Create the north arrow and the scale bar
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)
halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]

# 6.1 Add them inside the frame, the bar reads 50 km
arw_ = mf.add_appearance(arw, loc = (0.10, 0.76), size = 0.05,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.269,
                         text_prop_label = {'fontsize': 8,
                                            'path_effects': halo},
                         text_prop_unit = {'fontsize': 8,
                                           'path_effects': halo})

# 7. Save
fig.savefig('examples/figures/luoyang_terrain.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/luoyang_terrain.py
```

## Related

[`etools` guide](/docs/UserGuide/etools/) · [Style lab](/docs/Example/style_lab.html)
