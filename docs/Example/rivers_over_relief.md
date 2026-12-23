---
title: "Rivers over the relief"
date: 2026-12-23
---

The five river orders drawn on the hillshaded DEM with the boundary on top: a two-tone sheet where the drainage does the drawing.

<img src="/example/rivers_over_relief.png" alt="Rivers over the relief"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Five-order river network, Copernicus 30 m DEM, prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Rivers of the prefecture over its relief.

One raster and two vectors on the same map frame: the Copernicus DEM as the base,
the boundary as the frame outline, and the five-level river network on top.
"""

from gma import gio
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The three layers of the map
dem = gio.open_raster('examples/data/luoyang_dem.tif')
bnd = gio.open_vector('examples/data/luoyang.gpkg')
river = gio.open_vector('examples/data/luoyang_rivers.gpkg')

# 1. The map frame, in the local Albers of the raster
fig = plt.figure(figsize = (9.4, 8.2), dpi = 300)
ax = fig.add_subplot()
mf = plot.MapFrame(ax = ax, crs = dem.crs, bounds = bnd.bounds)
ol1 = mf.set_border(linewidths = 1.0)

# 2. Relief, rivers, and the outline of the prefecture
ml1 = mf.add_raster(dem, cmap = 'YlOrBr')
ml2 = mf.add_vector(river, edgecolors = '#2C6E9B', linewidths = 0.45)
ml3 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742', linewidths = 0.9)

# 3. Graticules, ticks and labels
gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                       lat_range = [34, 34.5, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
ol2 = gtl.set_outline(linewidths = 0.5)
tk = gtl.set_ticks(linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels(decimals = 1)

# 4. The legend, the compass and the scale bar
lgd = ml1.add_legend(loc = (1.09, 0.22), xsize = 0.032, ysize = 0.56,
                     title = 'Elevation (m)')
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)
halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]
arw_ = mf.add_appearance(arw, loc = (0.10, 0.78), size = 0.05,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.269,
                         text_prop_label = {'fontsize': 8,
                                            'path_effects': halo},
                         text_prop_unit = {'fontsize': 8,
                                           'path_effects': halo})

# 5. Save
fig.savefig('examples/figures/rivers_over_relief.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/rivers_over_relief.py
```

## Related

[`carto` guide](/docs/UserGuide/carto/plot/) · [Style lab](/docs/Example/style_lab.html)
