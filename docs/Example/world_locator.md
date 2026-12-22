---
title: "The built-in layers of inres"
date: 2026-12-23
---

Ocean, land, countries, lakes and rivers straight out of `carto.inres`, with a locator box carried into the Robinson frame and the prefecture enlarged beside it.

<img src="/example/world_locator.png" alt="The built-in layers of inres"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Built-in natural earth layers of gma; county boundaries of Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""A world drawn from the built-in layers, with Luoyang marked on it.

`carto.inres` ships the natural earth layers - ocean, land, countries, lakes and
rivers - so the world panel needs no data of its own; the small panel enlarges
the locator box with the prefecture that the rest of the examples use.
"""

from gma import gio, crs, smc
from gma.carto import plot, inres

import matplotlib.pyplot as plt

# 0. A Robinson frame for the world
robinson = crs.ProjectedCoordinateSystem(proj_method = crs.ProjMethods.Robinson())

# 1. The shape of both panels, taken from their own extents
world = (-180, -60, 180, 90)
county = gio.open_vector('examples/data/luoyang_counties.gpkg')
#    (the antimeridian itself wraps, so the width is measured one degree inside)
wx, wy = smc.query.coord_transform([(-179, world[1]), (179, world[3])],
                                   in_crs = 'EPSG:4326', out_crs = robinson).T
cx0, cy0, cx1, cy1 = county.bounds

plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig_w, fig_h = 13.0, 4.8
world_w, county_w = 0.58, 0.26
world_h = world_w * fig_w / ((wx[1] - wx[0]) / (wy[1] - wy[0]) * fig_h)
county_h = county_w * fig_w / ((cx1 - cx0) / (cy1 - cy0) * fig_h)

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)

# 2. The world: ocean, land, countries, lakes and rivers, all from inres
world_bottom = 0.100
ax1 = fig.add_axes((0.020, world_bottom, world_w, world_h))
mf1 = plot.MapFrame(ax = ax1, crs = robinson, bounds = world)
ol1 = mf1.set_border(linewidths = 1.0)
ml1 = mf1.add_vector(inres.WorldLayer.Ocean, facecolors = '#D6E9F5', edgecolors = 'none')
ml2 = mf1.add_vector(inres.WorldLayer.Land, facecolors = '#F2F0E6', edgecolors = 'none')
ml3 = mf1.add_vector(inres.WorldLayer.Country, facecolors = 'none',
                     edgecolors = '#8D99AE', linewidths = 0.25)
ml4 = mf1.add_vector(inres.WorldLayer.Lake, facecolors = '#D6E9F5', edgecolors = '#8D99AE',
                     linewidths = 0.2)
ml5 = mf1.add_vector(inres.WorldLayer.River, facecolors = 'none', edgecolors = '#7FA8C9',
                     linewidths = 0.2)

gtl = mf1.add_graticule(lon_range = [-180, -120, -60, 0, 60, 120, 180],
                        lat_range = [-60, -30, 0, 30, 60],
                        linewidths = 0.5, ls = (6, (6, 6)))
ol2 = gtl.set_outline(linewidths = 0.5)
tk = gtl.set_ticks(lengths = 0.008, linewidths = 0.5, edgecolors = 'black')
lb = gtl.set_labels(size = 7, hide = ['top', 'left'])

# 3. The locator box, given in degrees and carried into the frame of the map
box = [(105, 30), (120, 30), (120, 42), (105, 42), (105, 30)]
bx, by = smc.query.coord_transform(box, in_crs = 'EPSG:4326', out_crs = robinson).T
ax1.plot(bx, by, color = '#B03A2E', linewidth = 1.3)
ttl1 = ax1.set_title('The built-in layers of inres', fontsize = 9, pad = 6)

# 4. The box, enlarged: the prefecture of the other examples
county_bottom = world_bottom + (world_h - county_h) / 2
ax2 = fig.add_axes((0.660, county_bottom, county_w, county_h))
mf2 = plot.MapFrame(ax = ax2, crs = 'EPSG:4326', bounds = county.bounds)
ol3 = mf2.set_border(linewidths = 1.0)
ml6 = mf2.add_vector(county, facecolors = '#F2F0E6', edgecolors = '#495057',
                     linewidths = 0.4)

gt2 = mf2.add_graticule(lon_range = [111.5, 112, 112.5], lat_range = [34, 34.5, 35],
                        linewidths = 0.6, ls = (6, (6, 6)))
ol4 = gt2.set_outline(linewidths = 0.5)
tk2 = gt2.set_ticks(lengths = 0.014, linewidths = 0.6, edgecolors = 'black')
lb2 = gt2.set_labels(size = 7, decimals = 1, hide = ['top', 'right'])

arw = inres.Composs.Arrow()
arw_ = mf2.add_appearance(arw, loc = (0.09, 0.76), size = 0.08,
                          text_prop_label = {'fontsize': 7})
ttl2 = ax2.set_title('Inside the box', fontsize = 9, pad = 6)

# 5. Save
fig.savefig('examples/figures/world_locator.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/world_locator.py
```

## Related

[`carto` guide](/docs/UserGuide/carto/inres/) · [Style lab](/docs/Example/style_lab.html)
