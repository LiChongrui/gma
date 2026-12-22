---
title: "Smoothing a monthly series"
date: 2026-12-23
---

The same twelve monthly composites smoothed with a three-month and a five-month running mean: what the window buys in noise, what it costs in detail.

<img src="/example/smooth_series.png" alt="Smoothing a monthly series"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Twelve monthly LST composites of Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Smooth a monthly temperature stack in time, and see the noise go.

`math.smooth.moving_average` runs along the time axis of the twelve 2001
composites, so each month becomes the mean of its neighbours.
"""

from gma import gio
from gma import math as gmath
from gma.carto import plot

import matplotlib.pyplot as plt
import numpy as np

# 0. The twelve months of 2001, bands 2 to 13
lst = gio.open_raster('examples/data/luoyang_lst.tif')
months = lst.to_numpy(sel_bands = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
july = 6

# 1. Two smoothing windows along the time axis
smoothed = [('Raw July composite', months),
            ('Moving average, 3 months', gmath.smooth.moving_average(months, window_size = 3, axis = 0)),
            ('Moving average, 5 months', gmath.smooth.moving_average(months, window_size = 5, axis = 0))]

# 2. One typographic scale, and panel boxes that follow the shape of the window
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 12.8, 4.8
xb0, yb0, xb1, yb1 = lst.bounds
box_w = 0.245
box_h = box_w * fig_w / ((xb1 - xb0) / (yb1 - yb0) * fig_h)

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for i, (title, stack) in enumerate(smoothed):

    # 3. One panel per window, all of them in the same box
    left, bottom = 0.035 + i * 0.322, 0.100
    ax = fig.add_axes((left, bottom, box_w, box_h))
    layer = gio.Dataset(data = stack[july:july + 1], crs = lst.crs,
                        geo_transform = lst.geo_transform, nodata = lst.nodata)

    # 4. Create the map frame of the raster grid
    mf = plot.MapFrame(ax = ax, crs = lst.crs, bounds = lst.bounds)
    ol1 = mf.set_border(linewidths = 1.0)

    # 5. Add the layer, with one colour scale for all three panels
    ml1 = mf.add_raster(layer, cmap = 'YlOrRd', vmin = 25, vmax = 38)

    # 6. Add graticules
    gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5], lat_range = [34, 34.5, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 7, decimals = 1, hide = ['top', 'right'])

    # 7. Name the panel, close over its frame
    fig.text(left + box_w / 2, bottom + box_h + 0.025, title,
             ha = 'center', fontsize = 9)

# 8. One colour scale for the three panels, beside the closing frame
lgd = ml1.add_legend(loc = (1.05, 0.10), xsize = 0.045, ysize = 0.80,
                     title = 'LST (℃)')

# 9. Save
fig.savefig('examples/figures/smooth_series.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/smooth_series.py
```

## Related

[`math` guide](/docs/UserGuide/math/smooth/) · [Style lab](/docs/Example/style_lab.html)
