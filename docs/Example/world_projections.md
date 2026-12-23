---
title: "Three projections"
date: 2026-12-23
---

One world in a geographic, a Web Mercator and a Robinson frame. Every panel keeps the true shape of its frame, so the stretch Mercator puts on the high latitudes shows in the panel itself, and the kilometres the same latitudes cost are counted under the row.

<img src="/example/world_projections.png" alt="Three projections"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Built-in natural earth layers of gma; no data of its own. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""One world in three frames: geographic, Web Mercator and Robinson.

The ocean, land and country layers come from `carto.inres`, so a world sheet needs
no data of its own. Every box keeps the true shape of its frame, so the stretch a
projection puts on the high latitudes shows in the width of the panel itself.
"""

from gma import crs, smc
from gma.carto import plot, inres

import matplotlib.pyplot as plt

# 0. Three frames for the same world
robinson = crs.ProjectedCoordinateSystem(proj_method = crs.ProjMethods.Robinson())
frames = [('Geographic', 'EPSG:4326'),
          ('Web Mercator', 'EPSG:3857'),
          ('Robinson', robinson)]

# 1. The world, cut at 84 degrees where Mercator still ends
world = (-180, -84, 180, 84)

# 2. One typographic scale for the sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

box_h, gap_x, pad_l, pad_b = 2.55, 0.62, 0.45, 0.50
fig = plt.figure(figsize = (13.0, 4.4), dpi = 300)

# 3. Read the shape of every frame from the limits the frame itself sets
probe = fig.add_axes((0.05, 0.05, 0.2, 0.2))
aspects = []
for name, proj in frames:
    plot.MapFrame(ax = probe, crs = proj, bounds = world)
    px0, px1 = probe.get_xlim()
    py0, py1 = probe.get_ylim()
    aspects.append((px1 - px0) / (py1 - py0))
probe.remove()

# 4. One height for the whole row: the width of a box is then the width of a world
widths = [box_h * aspect for aspect in aspects]
fig_w = pad_l * 2 + sum(widths) + gap_x * (len(frames) - 1)
fig_h = pad_b + box_h + 0.95
fig.set_size_inches(fig_w, fig_h)

x0 = pad_l
for i, (name, proj) in enumerate(frames):

    # 5. Place the box by the aspect of its frame, not by a fixed grid
    box_w = widths[i]
    ax = fig.add_axes((x0 / fig_w, pad_b / fig_h, box_w / fig_w, box_h / fig_h))

    # 6. The frame, the ocean, the land and the borders, all from inres
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = world)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_vector(inres.WorldLayer.Ocean, facecolors = '#D6E9F5',
                        edgecolors = 'none')
    ml2 = mf.add_vector(inres.WorldLayer.Land, facecolors = '#F2F0E6',
                        edgecolors = 'none')
    ml3 = mf.add_vector(inres.WorldLayer.Country, facecolors = 'none',
                        edgecolors = '#8D99AE', linewidths = 0.25)

    # 7. Graticules, ticks and labels every 60 degrees of longitude
    gtl = mf.add_graticule(lon_range = [-180, -120, -60, 0, 60, 120, 180],
                           lat_range = [-60, -30, 0, 30, 60],
                           linewidths = 0.5, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.008, linewidths = 0.5, edgecolors = 'black')
    lb = gtl.set_labels(size = 7)

    # 8. Name the frame above the box
    fig.text((x0 + box_w / 2) / fig_w, (pad_b + box_h + 0.14) / fig_h, name,
             ha = 'center', fontsize = 9)

    x0 = x0 + box_w + gap_x

# 9. The numbers that tie the three boxes together: what the same latitudes cost
_, merc_y = smc.query.coord_transform([(0, -84), (0, 84)],
                                      in_crs = 'EPSG:4326',
                                      out_crs = 'EPSG:3857').T
_, edge_y = smc.query.coord_transform([(0, -84), (0, 84)],
                                      in_crs = 'EPSG:4326', out_crs = robinson).T
note = (f'84 S to 84 N costs {abs(merc_y[1] - merc_y[0]) / 1e3:,.0f} km of height '
        f'in Mercator and {abs(edge_y[1] - edge_y[0]) / 1e3:,.0f} km in Robinson')
fig.text(0.5, 0.14 / fig_h, note, ha = 'center', fontsize = 8.5, color = '#2F3742')

# 10. Save
fig.savefig('examples/figures/world_projections.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/world_projections.py
```

## Related

[`crs` guide](/docs/UserGuide/crs/) · [Style lab](/docs/Example/style_lab.html)
