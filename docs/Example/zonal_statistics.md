---
title: "Zonal statistics"
date: 2026-12-23
---

Per-county mean land surface temperature joined back to the polygons and drawn as a five-class map, so the urban core and the cool western county read at a glance.

<img src="/example/zonal_statistics.png" alt="Zonal statistics"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MODIS MYD11A2 monthly LST composite, county boundaries of Henan. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Mean land surface temperature of every county, as a classified map.

`smc.extraction.zonal_statistics` reads the county polygons against the monthly
temperature stack, and the annual mean becomes the fill colour of each polygon.
"""

from gma import gio, smc
from gma.carto import plot, inres

import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. The county polygons and the temperature stack of 2001
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
lst = gio.open_raster('examples/data/luoyang_lst.tif')

# 0.1 Bands 2 to 13 are the twelve months of 2001
year = gio.Dataset(data = lst.to_numpy(sel_bands = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]),
                   crs = lst.crs, geo_transform = lst.geo_transform, nodata = lst.nodata)
mean = np.mean(year.to_numpy(), axis = 0)
mean_layer = gio.Dataset(data = mean[np.newaxis], crs = lst.crs,
                         geo_transform = lst.geo_transform, nodata = lst.nodata)

# 1. The annual mean of every county
table = smc.extraction.zonal_statistics(county, mean_layer, agg_fun = np.mean)
values = np.asarray(table)[:, 0]

# 2. Five classes from the coldest to the warmest county
bounds = np.linspace(values.min(), values.max(), 6)
classes = np.clip(np.digitize(values, bounds) - 1, 0, 4)
palette = plt.get_cmap('YlOrRd')(np.linspace(0.12, 0.92, 5))
colors = palette[classes]

# 3. The map
fig = plt.figure(figsize = (9.8, 7.9), dpi = 300)
ax = fig.add_subplot()
mf = plot.MapFrame(ax = ax, bounds = county.bounds)
ol1 = mf.set_border(linewidths = 1.0)
ml1 = mf.add_vector(county, facecolors = colors, edgecolors = 'white', linewidths = 0.6)
ml2 = mf.add_vector(gio.open_vector('examples/data/luoyang.gpkg'), facecolors = 'none',
                    edgecolors = '#2F3742', linewidths = 1.0)

# 4. Graticules, ticks and labels
gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                       lat_range = [34, 34.5, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))
ol2 = gtl.set_outline(linewidths = 0.5)
tk = gtl.set_ticks(linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels(decimals = 1)

# 5. The five classes go into one categorical legend
handles = [mpatches.Patch(facecolor = palette[i], edgecolor = 'white',
                          label = f'{bounds[i]:.1f} - {bounds[i + 1]:.1f}')
           for i in range(5)]
lgd = ax.legend(handles = handles, loc = 'upper left', bbox_to_anchor = (1.02, 0.95),
                frameon = True, edgecolor = '#C9CED6', facecolor = 'white',
                borderpad = 0.7, labelspacing = 0.7, fontsize = 8,
                title = 'Mean LST (°C)', title_fontsize = 9,
                handlelength = 1.6, handleheight = 1.1)

# 6. The compass and the scale bar
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)
halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]
arw_ = mf.add_appearance(arw, loc = (0.09, 0.74), size = 0.05,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.273,
                         text_prop_label = {'fontsize': 8,
                                            'path_effects': halo},
                         text_prop_unit = {'fontsize': 8,
                                           'path_effects': halo})

# 7. Save
fig.savefig('examples/figures/zonal_statistics.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/zonal_statistics.py
```

## Related

[`smc` guide](/docs/UserGuide/smc/extraction/) · [Style lab](/docs/Example/style_lab.html)
