---
title: "A raster in a frame"
date: 2026-12-23
---

Open one band of a reflectance stack and draw it: border, graticule with ticks and labels, a legend outside the frame, a compass and a scale bar of the same weight. The shortest script of the set, and the shape the others copy.

<img src="/example/raster_frame.png" alt="A raster in a frame"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD09A1 2022 8-day reflectance stack over Luoyang, band 1. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
from gma import gio
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

# Typographic scale of the sheet
plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# 0. Open one band of a MODIS reflectance composite
raster = gio.open_raster('examples/data/modis_red_raw.tif')

# 1. Create the map frame, the raster extent is taken as it is
fig = plt.figure(figsize = (10.5, 7.4), dpi = 300)
ax = fig.add_subplot()
mf = plot.MapFrame(ax = ax, bounds = raster.bounds)

# 1.1 Set the map frame border
ol1 = mf.set_border(linewidths = 1.0)

# 2. Add the band
ml1 = mf.add_raster(raster, bands = 1, cmap = 'RdYlGn')

# 3. Add graticules
gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                       linewidths = 0.7, ls = (6, (6, 6)))

# 3.1 Set the graticule frame border
ol2 = gtl.set_outline(linewidths = 0.5)

# 3.2 Set the graticule ticks and labels on all four sides
tk = gtl.set_ticks(linewidths = 0.7, edgecolors = 'black')
lb = gtl.set_labels()

# 4. Add the legend of the band
lgd = ml1.add_legend(loc = (1.09, 0.22), xsize = 0.036, ysize = 0.56,
                     title = 'Counts')

# 5. Create the north arrow and the scale bar
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)
halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]

# 5.1 Add them inside the frame, the bar reads 50 km
arw_ = mf.add_appearance(arw, loc = (0.10, 0.76), size = 0.05,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.241,
                         text_prop_label = {'fontsize': 8,
                                            'path_effects': halo},
                         text_prop_unit = {'fontsize': 8,
                                           'path_effects': halo})

# 6. Save
fig.savefig('examples/figures/raster_frame.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/raster_frame.py
```

## Related

[`gio` guide](/docs/UserGuide/gio/) · [Style lab](/docs/Example/style_lab.html)
