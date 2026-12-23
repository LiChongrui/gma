---
title: "Gauges to a surface"
date: 2026-12-23
---

July land surface temperature sampled at seven stations, interpolated with IDW, then compared band by band with the satellite field: the error is reported, not hidden.

<img src="/example/surface_interpolation.png" alt="Gauges to a surface"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

MODIS MYD11A2 monthly LST composite, station list of Luoyang. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Interpolate the July surface temperature of Luoyang from seven stations.

The stations only give seven numbers, `smc.interp.idw` spreads them over the
prefecture, and the result is compared with the satellite grid it came from.
"""

from gma import crs, gio, smc
from gma.carto import plot, inres

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np

# 0. The July composite and the station list
lst = gio.open_raster('examples/data/luoyang_lst.tif')
station = gio.open_vector('examples/data/luoyang_stations.gpkg')

# 0.1 The local Albers projection of Luoyang, so that the scale bar reads in kilometres
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                              standard_parallel_1 = 33,
                                              standard_parallel_2 = 35)
proj = crs.ProjectedCoordinateSystem(proj_method = albers)

band = 9

# 1. The temperature at every station, and the satellite grid for reference
points = np.array([(ft.fields['经度_度'], ft.fields['纬度_度']) for ft in station])
values = np.asarray(smc.extraction.extract_values(points, lst, crs = 'EPSG:4326'))[:, band + 1]
july = gio.Dataset(data = lst.to_numpy(sel_bands = band)[0:1], crs = lst.crs,
                   geo_transform = lst.geo_transform, nodata = lst.nodata)
bnd = gio.open_vector('examples/data/luoyang.gpkg')

# 2. Inverse distance weighting on the same window as the composite
idw = smc.interp.idw(points, values, bounds = lst.bounds, resolution = 0.009,
                     crs = 'EPSG:4326', power = 2)
idw_layer = gio.Dataset(data = idw.data[np.newaxis], crs = lst.crs,
                        geo_transform = idw.geo_transform)

# 3. How far the interpolation is from the satellite grid, over the land pixels
reference = july.to_numpy()[0]
estimated = idw.data
valid = reference != lst.nodata
rmse = np.sqrt(np.mean((estimated[valid] - reference[valid]) ** 2))

# 4. Two panels: the satellite composite and the interpolated field
panels = [('Satellite composite, July', july), ('IDW from 7 stations', idw_layer)]

plt.rcParams['font.size'] = 9
plt.rcParams['axes.titlesize'] = 9.5
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

fig_w, fig_h = 10.4, 4.3
xb0, yb0, xb1, yb1 = lst.bounds

# 4.1 Panel, gap and margins in inches: the boxes keep the shape of the window
corners = smc.query.coord_transform([(xb0, yb0), (xb1, yb0), (xb1, yb1), (xb0, yb1)],
                                    in_crs = 'EPSG:4326', out_crs = proj)
east, north = corners[:, 0], corners[:, 1]
asp = (east.max() - east.min()) / (north.max() - north.min())
box_w, gap_x, pad_l, pad_b = 3.40, 0.75, 0.45, 0.60
box_h = box_w / asp

fig = plt.figure(figsize = (fig_w, fig_h), dpi = 300)
for i, (title, layer) in enumerate(panels):

    # 4.1 One panel per field
    x0, y0 = pad_l + i * (box_w + gap_x), pad_b
    ax = fig.add_axes((x0 / fig_w, y0 / fig_h, box_w / fig_w, box_h / fig_h))

    # 4.2 The map frame of the raster grid
    mf = plot.MapFrame(ax = ax, crs = proj, bounds = lst.bounds)
    ol1 = mf.set_border(linewidths = 1.0)
    ml1 = mf.add_raster(layer, cmap = 'YlOrRd', vmin = 25, vmax = 38)
    ml2 = mf.add_vector(bnd, facecolors = 'none', edgecolors = '#2F3742',
                        linewidths = 0.9)

    # 4.3 The stations that feed the interpolation
    if i == 1:
        ml3 = mf.add_vector(station, facecolors = '#1D3557', edgecolors = 'white',
                            linewidths = 0.6, pointmarkers = 'o', pointsizes = 16)

    # 4.4 Graticules
    gtl = mf.add_graticule(lon_range = [111.5, 112, 112.5],
                           lat_range = [34, 34.5, 35],
                           linewidths = 0.7, ls = (6, (6, 6)))
    ol2 = gtl.set_outline(linewidths = 0.5)
    tk = gtl.set_ticks(lengths = 0.012, linewidths = 0.7, edgecolors = 'black')
    lb = gtl.set_labels(decimals = 1)

    # 4.5 Name the panel, clear of its top labels
    fig.text((x0 + box_w / 2) / fig_w, (y0 + box_h + 0.10) / fig_h, title,
             ha = 'center', fontsize = 9.5)

# 5. Legend, the error of the interpolation, and the scale bar
lgd = ml1.add_legend(loc = (1.09, 0.10), xsize = 0.032, ysize = 0.80,
                     title = 'LST (℃)')
fig.text(0.5, (pad_b - 0.30) / fig_h, f'RMSE against the satellite grid: {rmse:.2f} K',
         ha = 'center', fontsize = 8.5, color = '#B03A2E')

halo = [pe.withStroke(linewidth = 1.6, foreground = 'white')]
arw = inres.Composs.Arrow()
scl = inres.ScaleBar.Alternating(divisions = 4, subdivisions = 2,
                                 numbers = 'ends', decimals = 0,
                                 unit = 'km', pad = (0.02, 0.06), height = 0.05)

arw_ = mf.add_appearance(arw, loc = (0.09, 0.72), size = 0.07,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo})
scl_ = mf.add_appearance(scl, loc = (0.085, 0.09), size = 0.2685,
                         text_prop_label = {'fontsize': 8, 'path_effects': halo},
                         text_prop_unit = {'fontsize': 8, 'path_effects': halo})

# 6. Save
fig.savefig('examples/figures/surface_interpolation.png', bbox_inches = 'tight')
```

## Run it

```bash
python examples/surface_interpolation.py
```

## Related

[`smc` guide](/docs/UserGuide/smc/interp/) · [Style lab](/docs/Example/style_lab.html)
