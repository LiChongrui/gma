---
title: "Tone correction"
date: 2026-12-23
---

Gamma below and above one, a logarithmic and a sigmoid correction on the same normalised band, each one keyword away from the next.

<img src="/example/gamma_scene.png" alt="Tone correction"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD09A1 2022 8-day composite over Luoyang, band 1. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Correcting the tone of one band: gamma, logarithm, sigmoid.

`math.correction` expects data between 0 and 1, so the red band is normalised
once and then passed through four corrections that differ only in one keyword.
"""

from gma import crs, gio, math as gm, smc
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np

# 0. The red band, scaled to 0 - 1
ref = gio.open_raster('examples/data/modis_red_raw.tif')
band = ref.to_numpy()[0].astype('float32')
band = (band - band.min()) / (band.max() - band.min())
bnd = gio.open_vector('examples/data/luoyang.gpkg')

# 0.1 The local Albers projection of Luoyang, so that the scale bar reads in kilometres
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. Five panels of the same band, four of them corrected
variants = [('Normalised', band),
            ('Gamma 0.5', gm.correction.gamma(band, gamma_v = 0.5)),
            ('Gamma 2.0', gm.correction.gamma(band, gamma_v = 2.0)),
            ('Logarithmic', gm.correction.log(band)),
            ('Sigmoid', gm.correction.sigmoid(band))]

# 2. One typographic scale, and panel boxes that follow the shape of the window
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 10.2, 6.2
xb0, yb0, xb1, yb1 = ref.bounds

# 2.1 Panel, gaps and margins in inches, so the labels of one panel clear the next
corners = smc.query.coord_transform([(xb0, yb0), (xb1, yb0), (xb1, yb1), (xb0, yb1)],
                                    in_crs = 'EPSG:4326', out_crs = proj)
east, north = corners[:, 0], corners[:, 1]
asp = (east.max() - east.min()) / (north.max() - north.min())
box_w, gap_x, gap_y, pad_l, pad_b = 2.70, 0.64, 0.40, 0.40, 0.45
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)
frames = []

for i, (name, data) in enumerate(variants):

    # 3. Place the panel in the three by two grid
    row, col = divmod(i, 3)
    x0 = pad_l + col * (box_w + gap_x)
    y0 = pad_b + (1 - row) * (box_h + gap_y)
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 4. Wrap the corrected band on the grid of the composite
    layer = gio.Dataset(data = np.clip(data, 0, 1)[None], crs = ref.crs,
                        geo_transform = ref.geo_transform)

    # 5. The map frame and the corrected band
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = ref.bounds)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = 'gray', vmin = 0, vmax = 1)
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#B03A2E',
                        linewidths = 0.6)

    # 6. Graticules, ticks and labels
    gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                           linewidths = 0.6, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.6, edgecolors = 'black')
    lb = gtl.set_labels(size = 7)

    # 7. Name the panel, and hang the grey scale once beside the closing panel
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, name,
             ha = 'center', fontsize = 9)
    if i == len(variants) - 1:
        lgd = ml1.add_legend(loc = (1.08, 0.10), xsize = 0.035, ysize = 0.80,
                             title = '', format = '%.1f')
    frames.append(mf)

# 8. The compass and the scale bar once, on the opening panel
halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)

arw_ = frames[0].add_appearance(arw, loc = (0.09, 0.67), size = 0.085,
                                text_prop_label = {'fontsize': 7,
                                                   'path_effects': halo})
scl_ = frames[0].add_appearance(scl, loc = (0.085, 0.09), size = 0.2415,
                                text_prop_label = {'fontsize': 7,
                                                   'path_effects': halo},
                                text_prop_unit = {'fontsize': 7,
                                                  'path_effects': halo})

# 9. Save
fig.savefig('examples/figures/gamma_scene.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/gamma_scene.py
```

## Related

[`math` guide](/docs/UserGuide/math/correction/) · [Style lab](/docs/Example/style_lab.html)
