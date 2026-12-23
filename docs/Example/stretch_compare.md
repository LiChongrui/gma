---
title: "Four stretches"
date: 2026-12-23
---

Percentage clip, two standard deviations, histogram equalisation and the raw counts, all of the same red band: the four panels differ only in the call that made them.

<img src="/example/stretch_compare.png" alt="Four stretches"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD09A1 2022 8-day composite over Luoyang, band 1. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Four ways to stretch the same MODIS band, side by side.

`math.stretch` turns raw counts into something a screen can show: a percentage
clip, a standard deviation clip, a histogram equalisation and a plain min-max
stretch, all from the same red band of the August composite.
"""

from gma import gio, math as gm
from gma.carto import plot, inres

import matplotlib.pyplot as plt

# 0. The red band of the composite, in raw counts
ref = gio.open_raster('examples/data/modis_red_raw.tif')
band = ref.to_numpy()[0].astype('float32')
bnd = gio.open_vector('examples/data/luoyang.gpkg')

# 1. Four stretches, one call each
variants = [('Raw counts', band),
            ('Percentage 2 - 98', gm.stretch.percentage(band, min_per = 2, max_per = 98)),
            ('Standard deviation, 2', gm.stretch.std(band, num_of_std = 2)),
            ('Histogram equalised', gm.stretch.hist_equalize(band))]

# 2. One typographic scale, and panel boxes that follow the shape of the window
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 9.6, 6.2
xb0, yb0, xb1, yb1 = ref.bounds

# 2.1 Panel, gaps and margins in inches: the boxes keep the shape of the window
asp = (xb1 - xb0) / (yb1 - yb0)
box_w, gap_x, gap_y, pad_l, pad_b = 2.95, 1.05, 0.55, 0.45, 0.50
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)
frames = []

for i, (name, data) in enumerate(variants):

    # 3. Place the panel in the two by two grid
    row, col = divmod(i, 2)
    x0 = pad_l + col * (box_w + gap_x)
    y0 = pad_b + (1 - row) * (box_h + gap_y)
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 4. Wrap the stretched band on the grid of the composite
    layer = gio.Dataset(data = data[None], crs = ref.crs,
                        geo_transform = ref.geo_transform)

    # 5. The map frame, the stretched band and the prefecture outline
    mf = plot.MapFrame(ax = ax, crs = ref.crs, bounds = ref.bounds)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = 'gray', vmin = float(data.min()),
                        vmax = float(data.max()))
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#B03A2E',
                        linewidths = 0.7)

    # 6. Graticules, ticks and labels
    gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 7)

    # 7. Name the panel and hang its grey scale beside the frame
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, name,
             ha = 'center', fontsize = 9)
    lgd = ml1.add_legend(loc = (1.09, 0.10), xsize = 0.035, ysize = 0.80,
                         title = '', format = '%.0f')
    frames.append(mf)

# 8. The compass once, on the opening panel; a degree frame carries no km scale
arw = inres.Composs.Arrow()
arw_ = frames[0].add_appearance(arw, loc = (0.08, 0.76), size = 0.10,
                                text_prop_label = {'fontsize': 7})

# 9. Save
fig.savefig('examples/figures/stretch_compare.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/stretch_compare.py
```

## Related

[`math` guide](/docs/UserGuide/math/stretch/) · [Style lab](/docs/Example/style_lab.html)
