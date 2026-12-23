---
title: "Three projections"
date: 2026-12-23
---

The same boundary in a geographic, a Web Mercator and a Tissot-corrected Albers frame: what the choice does to area and shape, measured rather than asserted.

<img src="/example/luoyang_projections.png" alt="Three projections"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Luoyang prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
from gma import gio, crs
from gma.carto import plot

import matplotlib.pyplot as plt

# 0. Three frames for one layer: geographic, Web Mercator, and an Albers fitted
#    to Luoyang
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
frames = [('Geographic', 'EPSG:4326'),
          ('Web Mercator', 'EPSG:3857'),
          ('Albers 112E', crs.ProjectedCoordinateSystem(proj_method = albers))]

# 1. Open the prefecture boundary and the extent every panel shares
bnd = gio.open_vector('examples/data/luoyang.gpkg')
minx, miny, maxx, maxy = bnd.bounds
pad = 0.1
extent = (minx - pad, miny - pad, maxx + pad, maxy + pad)

# 2. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

# 3. Draw the same layer in each frame, one panel of the same box per frame
xb0, yb0, xb1, yb1 = extent
asp = (xb1 - xb0) / (yb1 - yb0)
fig_w, fig_h = 12.0, 5.4
box_w, gap_x, pad_l, pad_b = 3.20, 0.80, 0.45, 0.85
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

for i, (name, proj) in enumerate(frames):

    # 4. Give every panel the same box, so the three frames stay comparable
    x0, y0 = pad_l + i * (box_w + gap_x), pad_b
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 5. Create the map frame of this projection
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = extent)
    ol1 = mf.set_border(linewidths = 1.0)
    bg = mf.set_background('#F2F2F2')

    # 6. Add the boundary
    ml1 = mf.add_vector(bnd, facecolors = '#E7DCC4',
                        edgecolors = '#2F3742', linewidths = 0.8)

    # 7. Add graticules
    gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                           lat_range = [33.5, 34, 34.5, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(decimals = 1, size = 7)

    # 8. Name the frame and give the planar area each one returns
    area = bnd.to_crs(proj)[0].geom.calculate_area()
    shown = f'{area / 1e6:,.0f} km²' if proj != 'EPSG:4326' else 'in square degrees'
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, name,
             ha = 'center', fontsize = 9)
    fig.text((x0 + box_w / 2) / fig_w, (y0 - 0.42) / fig_h, shown,
             ha = 'center', fontsize = 8.5, color = '#2F3742')

# 9. Save
fig.savefig('examples/figures/luoyang_projections.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/luoyang_projections.py
```

## Related

[`crs` guide](/docs/UserGuide/crs/) · [Style lab](/docs/Example/style_lab.html)
