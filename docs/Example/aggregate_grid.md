---
title: "Aggregating a DEM tenfold"
date: 2026-12-23
---

The same 30 m DEM reduced by the mean, the maximum and the minimum of 10 by 10 windows, each drawn in the coarse grid it now occupies.

<img src="/example/aggregate_grid.png" alt="Aggregating a DEM tenfold"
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

# 4. Three panels
fig = plt.figure(figsize = (12.6, 4.6), dpi = 300)

for i, (name, array) in enumerate(layers):

    # 5. Place the panel
    left = 0.035 + i * 0.325
    ax = fig.add_axes((left, 0.090, 0.245, 0.720))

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
    lb = gtl.set_labels(size = 7, decimals = 1, hide = ['top', 'right'])

    # 9. Name the panel and hang its colour scale beside the frame
    fig.text(left + 0.122, 0.835, name, ha = 'center', fontsize = 9)
    lgd = ml1.add_legend(loc = (1.04, 0.10), xsize = 0.030, ysize = 0.80,
                         title = '')

    # 10. The two reference objects once, on the opening panel
    if i == 0:
        arw = inres.Composs.Arrow()
        scl = inres.ScaleBar.Alternating(divisions = 2, decimals = 0,
                                         numbers = 'ends', unit = 'km', pad = 0.30)
        arw_ = mf.add_appearance(arw, loc = (0.07, 0.78), size = 0.045,
                                 text_prop_label = {'fontsize': 7})
        scl_ = mf.add_appearance(scl, loc = (0.07, 0.07), size = 0.22,
                                 text_prop_label = {'fontsize': 7},
                                 text_prop_unit = {'fontsize': 7})

# 11. Save
fig.savefig('examples/figures/aggregate_grid.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/aggregate_grid.py
```

## Related

[`math` guide](/docs/UserGuide/math/kernel/) · [Style lab](/docs/Example/style_lab.html)
