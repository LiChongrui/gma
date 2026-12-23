---
title: "Seven interpolators scored"
date: 2026-12-23
---

Two hundred elevations lifted out of the DEM and put back by ANUSPLIN, IDW, kriging, RBF, natural neighbour, nearest and a global trend, then scored against the grid they came from.

<img src="/example/interp_scored.png" alt="Seven interpolators scored"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Copernicus 30 m DEM, Luoyang prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Seven interpolators rebuild one DEM, and `math.evaluation` scores them.

Two hundred elevations are taken out of the prefecture DEM, ANUSPLIN and the six
other methods of `smc.interp` are each asked to draw the surface back from them,
and every result is compared with the grid it came from: eight panels show what
the methods look like, the ninth one shows what they cost.
"""

from gma import gio, smc, math
from gma.carto import plot, inres

import matplotlib.pyplot as plt
import numpy as np

# 0. The DEM to be rebuilt and the prefecture outline
dem = gio.open_raster('examples/data/luoyang_dem.tif')
array = dem.to_numpy()[0]
gt, nodata = dem.geo_transform, dem.nodata
bnd = gio.open_vector('examples/data/luoyang.gpkg')

# 1. Two hundred samples from the valid cells, the seed fixed so the figure repeats
valid = np.argwhere(array != nodata)
np.random.seed(7)
pick = valid[np.random.choice(len(valid), 200, replace = False)]
heights = array[pick[:, 0], pick[:, 1]]
points = [(gt[0] + (col + 0.5) * gt[1], gt[3] + (row + 0.5) * gt[5])
          for row, col in pick]

# 2. Seven interpolators of `smc.interp`, all of them on the same 500 m window
methods = [('ANUSPLIN', smc.interp.anusplin),
           ('IDW', smc.interp.idw),
           ('Kriging', smc.interp.kriging),
           ('RBF', smc.interp.rbf),
           ('Natural neighbor', smc.interp.natural_neighbor),
           ('Nearest', smc.interp.nearest),
           ('Global trend', smc.interp.trend)]

fields, shapes = [], []
for name, method in methods:
    result = method(points, list(heights), bounds = dem.bounds,
                    resolution = 500, crs = dem.crs)
    data = result.data
    shapes.append(data.shape)
    fields.append(gio.Dataset(data = data[np.newaxis], crs = dem.crs,
                              geo_transform = result.geo_transform))

# 3. The same window cut out of the source DEM, the truth the seven methods aim at
grid_gt = fields[0].geo_transform
rows, cols = shapes[0]
x_centre = grid_gt[0] + (np.arange(cols) + 0.5) * grid_gt[1]
y_centre = grid_gt[3] + (np.arange(rows) + 0.5) * grid_gt[5]
src_col = np.clip(((x_centre - gt[0]) / gt[1]).astype(int), 0, array.shape[1] - 1)
src_row = np.clip(((y_centre - gt[3]) / gt[5]).astype(int), 0, array.shape[0] - 1)
truth = array[np.ix_(src_row, src_col)].astype(float)
land = truth != nodata
truth[~land] = np.nan
truth_layer = gio.Dataset(data = truth[np.newaxis], crs = dem.crs,
                          geo_transform = grid_gt, nodata = np.nan)

# 4. Score every method against the truth, over the pixels both of them cover
scores = []
for (name, _), layer in zip(methods, fields):
    guess = layer.to_numpy()[0]
    both = land & np.isfinite(guess)
    rmse = math.evaluation.RMSE(truth[both], guess[both], axis = None)
    mae = math.evaluation.MAE(truth[both], guess[both], axis = None)
    r2 = math.evaluation.R2(truth[both], guess[both], axis = None)
    scores.append((name, float(rmse), float(mae), float(r2)))

# 5. One typographic scale for the whole sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 6.5
plt.rcParams['ytick.labelsize'] = 6.5

fig_w, fig_h = 10.0, 9.2
xb0, yb0, xb1, yb1 = bnd.bounds

# 5.1 Panel, gaps and margins in inches: the map fills its axes, nothing stretches
asp = (xb1 - xb0) / (yb1 - yb0)
box_w, gap_x, gap_y, pad_l, pad_b = 2.55, 0.46, 0.42, 0.35, 0.32
box_h = box_w / asp
left_of = lambda col: pad_l + col * (box_w + gap_x)
bottom_of = lambda row: pad_b + (2 - row) * (box_h + gap_y)

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)
panels = [('Source DEM', truth_layer)] + list(zip([name for name, _ in methods], fields))

for i, (name, layer) in enumerate(panels):

    # 6. Three columns, three rows; the ninth cell is left for the table
    row, col = divmod(i, 3)
    x0, y0 = left_of(col), bottom_of(row)
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 7. The map frame of the prefecture, the field and its outline
    mf = plot.MapFrame(ax = ax, crs = dem.crs, bounds = bnd.bounds)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = 'YlOrBr', vmin = 100, vmax = 2000)
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742',
                        linewidths = 0.7)

    # 8. Graticules, ticks and labels on every panel
    gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                           lat_range = [34, 34.5, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 6.5, decimals = 1)

    # 9. The name carries its own error, so the panels read without the table
    if i == 0:
        title = 'Source DEM, 200 samples'
    else:
        title = f'{name}, RMSE {scores[i - 1][1]:.0f} m'
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, title,
             ha = 'center', fontsize = 8.5)

    # 10. One colour scale for the whole sheet, hung in the open margin on the right
    if i == 2:
        lgd = ml1.add_legend(loc = (1.10, 0.10), xsize = 0.030, ysize = 0.80,
                             title = 'm')

    # 10.1 The north arrow and the scale bar once, on the opening panel
    if i == 0:
        arw = inres.Composs.Arrow()
        scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                         numbers = 'ends', decimals = 0,
                                         unit = 'km', pad = (0.02, 0.06),
                                         height = 0.05)

        arw_ = mf.add_appearance(arw, loc = (0.09, 0.70), size = 0.06,
                                 text_prop_label = {'fontsize': 6.5})
        scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.2717,
                                 text_prop_label = {'fontsize': 6.5},
                                 text_prop_unit = {'fontsize': 6.5})

# 11. The last cell: what the seven methods cost, as a table
tx, ty = left_of(2) + 0.20, bottom_of(2)
tw = fig_w - 0.30 - tx
ax = fig.add_axes((tx / fig_w, ty / fig_h, tw / fig_w, box_h / fig_h))
ax.axis('off')
table = ax.table(cellText = [[name, f'{rmse:.0f}', f'{mae:.0f}', f'{r2:.2f}']
                             for name, rmse, mae, r2 in scores],
                 colLabels = ['Method', 'RMSE', 'MAE', 'R2'],
                 colWidths = [0.46, 0.18, 0.18, 0.18],
                 loc = 'center', cellLoc = 'center')
table.auto_set_font_size(False)
table.set_fontsize(7)
table.scale(1.0, 1.30)
fig.text((tx + tw / 2) / fig_w, (ty + box_h + 0.22) / fig_h,
         'Error against the source DEM', ha = 'center', fontsize = 8.5)
fig.text((tx + tw / 2) / fig_w, (ty + box_h + 0.10) / fig_h,
         'RMSE and MAE in metres', ha = 'center', fontsize = 7, color = '#5A6673')

# 12. Save
fig.savefig('examples/figures/interp_scored.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/interp_scored.py
```

## Related

[`smc` guide](/docs/UserGuide/smc/interp/) · [Style lab](/docs/Example/style_lab.html)
