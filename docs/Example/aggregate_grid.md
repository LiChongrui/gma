---
title: "Aggregating a DEM"
date: 2026-12-23
---

The same 30 m DEM reduced by the mean, the maximum and the minimum of 10 by 10 windows, each drawn in the coarse grid it now occupies.

<img src="/example/aggregate_grid.png" alt="Aggregating a DEM"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Copernicus 30 m DEM of Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Aggregating a 30 m DEM into coarser cells with three rules.

`math.kernel.aggregate` reduces any array by non-overlapping windows; the DEM of
Luoyang is reduced tenfold by the mean, the maximum and the minimum, and each
result is drawn in the grid it now occupies.
"""

from gma import gio, crs, math as gm
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt

# 0. The DEM and the local Albers frame
dem = gio.open_raster('examples/data/luoyang_dem.tif')
data = dem.to_numpy()[0]
bnd = gio.open_vector('examples/data/luoyang.gpkg')
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. Tenfold aggregation, one rule at a time
size = 10
layers = [('Mean of 10 by 10, m', gm.kernel.aggregate(data, size = size, method = 'Mean')),
          ('Maximum of 10 by 10, m', gm.kernel.aggregate(data, size = size, method = 'Max')),
          ('Minimum of 10 by 10, m', gm.kernel.aggregate(data, size = size, method = 'Min'))]

# 2. The coarse grid keeps the origin of the fine one
geo_transform = list(dem.geo_transform)
geo_transform[1] *= size
geo_transform[5] *= size

# 3. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

# 4. Three panels, sized and spaced in inches so the labels of one clear the next
xb0, yb0, xb1, yb1 = bnd.bounds
asp = (xb1 - xb0) / (yb1 - yb0)
fig_w, fig_h = 12.6, 4.0
box_w, gap_x, pad_l, pad_b = 3.00, 0.85, 0.45, 0.50
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for i, (name, array) in enumerate(layers):

    # 5. Place the panel
    x0, y0 = pad_l + i * (box_w + gap_x), pad_b
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 6. Wrap the aggregated array in the coarse grid
    layer = gio.Dataset(data = array[None], crs = proj,
                        geo_transform = geo_transform)

    # 7. The map frame, the coarse DEM and the prefecture outline
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = bnd.bounds)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = 'YlOrBr', vmin = 0, vmax = 2200)
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742',
                        linewidths = 0.7)

    # 8. Graticules, ticks and labels
    gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5], lat_range = [34, 34.5, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 7, decimals = 1)

    # 9. Name the panel and hang its colour scale beside the frame
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, name,
             ha = 'center', fontsize = 9)
    lgd = ml1.add_legend(loc = (1.09, 0.10), xsize = 0.028, ysize = 0.80,
                         title = '')

    # 10. The two reference objects once, on the opening panel
    if i == 0:
        arw = inres.Composs.Arrow()
        scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                         numbers = 'ends', decimals = 0,
                                         unit = 'km', pad = (0.02, 0.14),
                                         height = 0.05)
        halo = [pe.withStroke(linewidth = 1.4, foreground = 'white')]
        arw_ = mf.add_appearance(arw, loc = (0.09, 0.76), size = 0.045,
                                 text_prop_label = {'fontsize': 7,
                                                    'path_effects': halo})
        scl_ = mf.add_appearance(scl, loc = (0.085, 0.10), size = 0.299,
                                 text_prop_label = {'fontsize': 7,
                                                    'path_effects': halo},
                                 text_prop_unit = {'fontsize': 7,
                                                   'path_effects': halo})

# 11. Save
fig.savefig('examples/figures/aggregate_grid.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/aggregate_grid.py
```

## Related

[`math` guide](/docs/UserGuide/math/kernel/) · [Style lab](/docs/Example/style_lab.html)
