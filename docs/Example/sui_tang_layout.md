---
title: "The five capitals"
date: 2026-12-23
---

Five walled cities on the relief, framed on the city rather than the prefecture: a title band, a city-scale graticule, labels on the polygons, and the compass and scale bar sized to the sheet.

<img src="/example/sui_tang_layout.png" alt="The five capitals"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Heritage polygons of the five capitals, Copernicus 30 m DEM. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""A poster of the capital-city sites over the relief around Luoyang.

Five walled cities from the heritage layer sit on the Copernicus DEM, in one frame
zoomed to the city, with a key that names each reign.
"""

from gma import gio, smc
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The layers
bnd = gio.open_vector('examples/data/luoyang.gpkg')
heritage = gio.open_vector('examples/data/luoyang_heritage.gpkg')
dem = gio.open_raster('examples/data/luoyang_dem.tif')

# 1. The degree window of the sites, with a margin of four hundredths of a degree
pts = smc.query.coord_transform([(heritage.bounds[0], heritage.bounds[1]),
                                 (heritage.bounds[2], heritage.bounds[3])],
                                in_crs = heritage.crs, out_crs = 'EPSG:4326')
extent = (pts[:, 0].min() - 0.05, pts[:, 1].min() - 0.08,
          pts[:, 0].max() + 0.05, pts[:, 1].max() + 0.08)

# 2. The frame of the city
fig = plt.figure(figsize = (9.8, 7.0), dpi = 300)
ax = fig.add_subplot()
mf = plot.MapFrame(ax = ax, bounds = extent)
ol1 = mf.set_border(linewidths = 1.2)

# 3. Relief as the base, the walled cities as one solid tone, the boundary as a thin line
ml1 = mf.add_raster(dem, cmap = 'YlOrBr')
ml2 = mf.add_vector(heritage, facecolors = '#B03A2E', edgecolors = 'white', linewidths = 0.7)
ml3 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742', linewidths = 0.8)

# 4. Graticules at a tenth of a degree, the city scale
gtl = mf.add_graticule(lon_range = np.arange(112.45, 112.8, 0.1),
                       lat_range = np.arange(34.6, 34.81, 0.1),
                       linewidths = 0.7, ls = (6, (6, 6)))
ol2 = gtl.set_outline(linewidths = 0.5)
tk = gtl.set_ticks(linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels(decimals = 2, size = 8)

# 5. A name on each walled city, and the ramp key on the side
lbl = ml2.add_labels(labels = ['Han-Wei', 'Shang', 'Sui-Tang', 'Xia', 'Zhou'],
                     size = 8, color = '#3B2A12', weight = 'bold',
                     bbox = dict(facecolor = 'white', edgecolor = 'none',
                                 alpha = 0.72, pad = 1.2))
lgd = ml1.add_legend(loc = (1.09, 0.10), xsize = 0.030, ysize = 0.52,
                     title = 'Elevation (m)')

# 6. Compass and scale bar, inside the frame at a comparable weight
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)
halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]
arw_ = mf.add_appearance(arw, loc = (0.075, 0.66), size = 0.05,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.233,
                         text_prop_label = {'fontsize': 8,
                                            'path_effects': halo},
                         text_prop_unit = {'fontsize': 8,
                                           'path_effects': halo})

# 7. Title band
fig.text(0.02, 0.945, 'Five capitals of Luoyang', fontsize = 14, fontweight = 'bold',
         ha = 'left')
fig.text(0.02, 0.905, 'Walled cities of five dynasties on the Copernicus relief, '
                      'the prefecture boundary in a dark line', fontsize = 8.5,
         color = '#6B7280', ha = 'left')

# 8. Save
fig.savefig('examples/figures/sui_tang_layout.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/sui_tang_layout.py
```

## Related

[`carto` guide](/docs/UserGuide/carto/plot/) · [Style lab](/docs/Example/style_lab.html)
