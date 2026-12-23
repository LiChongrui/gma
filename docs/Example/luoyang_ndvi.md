---
title: "Cloud screening on NDVI"
date: 2026-12-23
---

NDVI from the red and near-infrared bands, the StateQA cloud mask, and the same composite once the screened pixels are replaced: three panels that share one scale.

<img src="/example/luoyang_ndvi.png" alt="Cloud screening on NDVI"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MYD09A1 2022 8-day composite over Luoyang, StateQA layer. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
from gma import gio, rsvi
from gma.carto import plot

import matplotlib.pyplot as plt
import numpy as np

# 0. Open the red, near-infrared and StateQA layers of one 8-day composite
red = gio.open_raster('examples/data/modis_red_raw.tif')
nir = gio.open_raster('examples/data/modis_nir_raw.tif')
qa = gio.open_raster('examples/data/modis_qa_raw.tif')
red_clr = gio.open_raster('examples/data/modis_red_clean.tif')
nir_clr = gio.open_raster('examples/data/modis_nir_clean.tif')

# 1. NDVI, before and after the screen
ndvi_raw = rsvi.index.NDVI(red.to_numpy().astype('float32'),
                           nir.to_numpy().astype('float32'))
ndvi_clr = rsvi.index.NDVI(red_clr.to_numpy().astype('float32'),
                           nir_clr.to_numpy().astype('float32'))

# 2. The pixels StateQA calls cloud: bits 0-1 cloud, bits 8-9 cirrus confidence
bits = qa.to_numpy().astype('int32')
state = np.bitwise_and(bits, 3)
cirrus = np.bitwise_and(np.right_shift(bits, 8), 3)
mask = (state == 1) | (state == 2) | (cirrus >= 2)

# 3. The composite with the most cloud is the one worth showing
band = int(np.argmax(mask.reshape(mask.shape[0], -1).mean(axis = 1)))

# 4. Wrap the three layers on the same grid
raw = gio.Dataset(data = ndvi_raw[band:band + 1], crs = red.crs,
                  geo_transform = red.geo_transform)
drop = gio.Dataset(data = mask[band:band + 1].astype('float32'), crs = red.crs,
                   geo_transform = red.geo_transform)
clr = gio.Dataset(data = ndvi_clr[band:band + 1], crs = red.crs,
                  geo_transform = red.geo_transform)

# 5. Three panels: clouds inside, the pixels dropped, the screen applied
panels = [(f'NDVI, composite {band + 1}', raw, 'RdYlGn', -0.1, 0.9),
          ('Pixels the screen drops', drop, 'Reds', 0, 1),
          ('NDVI, screened', clr, 'RdYlGn', -0.1, 0.9)]

plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 12.6, 4.2
xb0, yb0, xb1, yb1 = red.bounds

# 5.1 Panel, gaps and margins in inches: the boxes keep the shape of the window
asp = (xb1 - xb0) / (yb1 - yb0)
box_w, gap_x, pad_l, pad_b = 3.00, 0.62, 0.45, 0.50
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for i, (name, layer, cmap, vmin, vmax) in enumerate(panels):

    # 6. One panel per step, all of them in the same box
    x0, y0 = pad_l + i * (box_w + gap_x), pad_b
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 6.1 Create the map frame of the raster grid
    mf = plot.MapFrame(ax = ax, crs = red.crs, bounds = red.bounds)
    ol1 = mf.set_border(linewidths = 1.0)

    # 6.2 Add the layer
    ml1 = mf.add_raster(layer, cmap = cmap, vmin = vmin, vmax = vmax)

    # 6.3 Add graticules
    gtl = mf.add_graticule(lon_range = [111, 112, 113], lat_range = [34, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 7)

    # 6.4 Name the panel, close over its frame
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, name,
             ha = 'center', fontsize = 9)

# 7. Add the legend of the NDVI, once, on the screened panel
lgd = ml1.add_legend(loc = (1.09, 0.10), xsize = 0.032, ysize = 0.80,
                     title = 'NDVI')

# 8. Save
fig.savefig('examples/figures/luoyang_ndvi.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/luoyang_ndvi.py
```

## Related

[`rsvi` guide](/docs/UserGuide/rsvi/) · [Style lab](/docs/Example/style_lab.html)
