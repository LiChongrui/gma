---
title: "The whole terrain toolbox"
date: 2026-12-23
---

Slope, aspect, hillshade, roughness and the topographic position index out of one DEM, each written to the GDAL memory workspace and drawn in the same frame: what five calls of `etools` make of the same elevation grid.

<img src="/example/terrain_derivatives.png" alt="The whole terrain toolbox"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

Copernicus 30 m DEM, Luoyang prefecture outline. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""The whole terrain toolbox of `etools` on one DEM of Luoyang.

Slope, aspect, hillshade, roughness and the topographic position index are all
derived from the same elevation grid; each one is written to the GDAL memory
workspace, so nothing touches the disk on the way to the figure.
"""

from gma import gio, crs, etools
from gma.carto import plot, inres

import matplotlib.pyplot as plt

# 0. An Albers projection fitted to Luoyang: 112E, standard parallels 33N/35N
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. The DEM and the prefecture boundary
dem_file = 'examples/data/luoyang_dem.tif'
dem = gio.open_raster(dem_file)
bnd = gio.open_vector('examples/data/luoyang.gpkg')
extent = bnd.bounds

# 2. Five derivatives, one call each, all of them in memory
slope = etools.slope(dem_file, '/vsimem/slope.tif', use_degree = True)
aspect = etools.aspect(dem_file, '/vsimem/aspect.tif')
hillshade = etools.hillshade(dem_file, '/vsimem/hillshade.tif')
roughness = etools.roughness(dem_file, '/vsimem/roughness.tif')
tpi = etools.tpi(dem_file, '/vsimem/tpi.tif')

# 3. Six panels: the source grid first, then what each tool makes of it
panels = [('Elevation (m)', dem, 'YlOrBr', 0, 2200),
          ('Slope (degree)', slope, 'magma', 0, 60),
          ('Aspect (degree from north)', aspect, 'hsv', 0, 360),
          ('Hillshade (315/45)', hillshade, 'gray', 0, 255),
          ('Roughness (m)', roughness, 'magma', 0, 40),
          ('TPI (m)', tpi, 'RdBu_r', -20, 20)]

# 4. One typographic scale for the whole sheet
plt.rcParams['font.size'] = 8
plt.rcParams['xtick.labelsize'] = 7
plt.rcParams['ytick.labelsize'] = 7

fig = plt.figure(figsize = (13.4, 8.8), dpi = 300)

for i, (name, layer, cmap, vmin, vmax) in enumerate(panels):

    # 5. Place the panel in the grid: three columns, two rows, equal gutters
    row, col = divmod(i, 3)
    left = 0.040 + col * 0.315
    bottom = 0.505 if row == 0 else 0.075
    ax = fig.add_axes((left, bottom, 0.235, 0.360))

    # 6. Create the map frame of the Albers CRS, zoomed to the prefecture
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = extent)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = cmap, vmin = vmin, vmax = vmax)

    # 7. The prefecture boundary on top of every derivative
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742',
                        linewidths = 0.7)

    # 8. Graticules, ticks and labels
    gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                           lat_range = [34, 34.5, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(size = 7, decimals = 1, hide = ['top', 'right'])

    # 9. Name the panel and hang its colour scale beside the frame
    fig.text(left + 0.118, bottom + 0.372, name, ha = 'center', fontsize = 9)
    lgd = ml1.add_legend(loc = (1.03, 0.10), xsize = 0.030, ysize = 0.80,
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
fig.savefig('examples/figures/terrain_derivatives.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/terrain_derivatives.py
```

## Related

[`etools` guide](/docs/UserGuide/etools/) · [Style lab](/docs/Example/style_lab.html)
