---
title: Rain gauges to a surface
date: 2026-12-22
---

A point-to-raster workflow: interpolate annual precipitation from 60 gauges with inverse distance weighting, wrap the result as a raster dataset, draw it with a colour bar and put the gauges back on top.

<img src="/example/interpolate_rainfall.png" alt="Rain gauges to a surface"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""Rain-gauge precipitation to a continuous surface by inverse distance weighting.

Run: python examples/interpolate_rainfall.py
Out: examples/figures/interpolate_rainfall.png
"""

import gma
import matplotlib
matplotlib.use('Agg')
import pandas as pd
from gma import gio, smc, sample_data as sd
from gma.carto import inres
from gma.carto.plot import MapFrame

# Step 1 - read the gauge table: coordinates and annual precipitation
sites = pd.read_csv(sd.path('sites'))
pad = 0.004
bounds = [sites['lon'].min() - pad, sites['lat'].min() - pad,
          sites['lon'].max() + pad, sites['lat'].max() + pad]

# Step 2 - interpolate the point values onto a regular grid
grid = smc.interp.idw(sites[['lon', 'lat']].values, sites['pr'].values,
                      bounds=bounds, resolution=0.0005, crs='EPSG:4326',
                      n_neighbors=12, power=2)

# Step 3 - wrap the result as a raster dataset so the map frame can draw it
ds = gio.Dataset(data=grid.data, crs='EPSG:4326',
                 geo_transform=grid.geo_transform)

# Step 4 - draw the surface, then put the gauges back on top
gauges = gio.read_dataframe(sites, geom_col='x', encoding='PointFromColumns',
                            x='lon', y='lat', gtype='Point')
compass = inres.Composs.Dial(size=9)
bar = inres.ScaleBar.Alternating(length=0.30, divisions=2, decimals=1,
                                 unit='km', size=9)

mf = MapFrame(bounds=bounds)
pr = mf.add_raster(ds, cmap='YlGnBu')
lgd = pr.add_legend(loc=(0.72, 0.10), xsize=0.035, ysize=0.34,
                    title='Annual precipitation (mm)')
lgd.ax.set_facecolor('white')
lgd.ax.set_zorder(10)
mf.add_vector(gauges, facecolors='white', edgecolors='#333333',
              pointsizes=16, linewidths=0.8)
mf.add_appearance(compass, loc=(0.06, 0.78), size=0.065)
mf.add_appearance(bar, loc=(0.05, 0.05))

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/interpolate_rainfall.png', dpi=150,
            bbox_inches='tight', pad_inches=0.06)
print(sites['pr'].describe().round(1).to_string())
```

## Steps

- `smc.interp.idw(points, values, bounds = ..., resolution = ..., n_neighbors = ..., power = ...)` returns a grid object.
- The grid is not a dataset, so `gio.Dataset(data = ..., crs = ..., geo_transform = ...)` wraps it before plotting.
- `mf.add_raster(dataset, cmap = ...)` draws the surface; keep `cmap` explicit, it has no default here.
- `add_legend(xsize = ..., ysize = ...)` sizes the colour bar as a fraction of the frame, which matters on a small map.
- `gio.read_dataframe(..., encoding = "PointFromColumns")` turns the gauge table into a point layer for overlaying.

## Run it

```bash
python examples/interpolate_rainfall.py
```

## Related

[MapFrame](/docs/UserGuide/carto/MapFrame.html) · [Composs](/docs/UserGuide/carto/appearance/Composs.html) · [ScaleBar](/docs/UserGuide/carto/appearance/ScaleBar.html) · [StyleLab](/docs/Example/style_lab.html)
