---
title: "GI, BRI and CIGreen"
date: 2026-12-23
---

Three band ratios that need no short wave infrared: greenness, the brightness ratio and the chlorophyll index, each one keyword away from the next on the same three bands.

<img src="/example/spectral_extra.png" alt="GI, BRI and CIGreen"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD09A1 2022 8-day composite over Luoyang, three bands. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Three band ratios of `rsvi.index` that `spectral_suite` leaves out.

Greenness, the brightness ratio and the chlorophyll index pair the same three
reflectance bands in different denominators; none of them needs the short wave
infrared, which the swath composite carries only as striped scan edges.
"""

from gma import gio, rsvi
from gma.carto import plot, inres

import matplotlib.pyplot as plt

# 0. The three bands of the same August composite
red = gio.open_raster('examples/data/modis_red_raw.tif')
band = red.to_numpy(sel_bands = 1)[0].astype('float32')
green = gio.open_raster('examples/data/modis_green_raw.tif')
green = green.to_numpy(sel_bands = 1)[0].astype('float32')
nir = gio.open_raster('examples/data/modis_nir_raw.tif')
nir = nir.to_numpy(sel_bands = 1)[0].astype('float32')
bnd = gio.open_vector('examples/data/luoyang.gpkg')

# 1. One call per index, only the bands each one asks for
indices = [('GI, greenness ratio', rsvi.index.GI(green, band), 'YlGn', 0.6, 2.0),
           ('BRI, brightness ratio', rsvi.index.BRI(nir, band), 'YlOrBr', 1.0, 20),
           ('CIGreen, chlorophyll index',
            rsvi.index.CIGreen(green, band), 'RdYlGn', -0.15, 0.35)]

# 2. One typographic scale, and panel boxes that follow the shape of the window
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 12.6, 3.7
xb0, yb0, xb1, yb1 = red.bounds

# 2.1 Panel, gaps and margins in inches: the boxes keep the shape of the window
asp = (xb1 - xb0) / (yb1 - yb0)
box_w, gap_x, pad_l, pad_b = 2.95, 0.75, 0.45, 0.50
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)
frames = []

for i, (name, data, cmap, vmin, vmax) in enumerate(indices):

    # 3. Three panels in one row
    x0, y0 = pad_l + i * (box_w + gap_x), pad_b
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 4. Wrap the index on the grid of the composite
    layer = gio.Dataset(data = data[None], crs = red.crs,
                        geo_transform = red.geo_transform)

    # 5. Create the map frame of that grid
    mf = plot.MapFrame(ax = ax, crs = red.crs, bounds = red.bounds)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = cmap, vmin = vmin, vmax = vmax)

    # 6. The prefecture boundary, so each index reads against the map
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742',
                        linewidths = 0.7)

    # 7. Graticules, ticks and labels
    gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 7)

    # 8. Name the panel and hang its colour scale beside the frame
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, name,
             ha = 'center', fontsize = 9)
    lgd = ml1.add_legend(loc = (1.08, 0.10), xsize = 0.030, ysize = 0.80,
                         title = '')
    frames.append(mf)

# 9. The compass once, on the opening panel
arw = inres.Composs.Arrow()
arw_ = frames[0].add_appearance(arw, loc = (0.12, 0.68), size = 0.10,
                                text_prop_label = {'fontsize': 7})

# 10. Save
fig.savefig('examples/figures/spectral_extra.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/spectral_extra.py
```

## Related

[`rsvi` guide](/docs/UserGuide/rsvi/) · [Style lab](/docs/Example/style_lab.html)
