---
title: NDVI from a band stack
date: 2026-12-22
---

A spectral-index workflow: open an eight-band surface reflectance stack, take the red and near-infrared bands, compute NDVI and map it on the same kind of frame as the other examples.

<img src="/example/ndvi_map.png" alt="NDVI from a band stack"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Script

```python
"""NDVI from a multispectral stack and a quick vegetation map.

Run: python examples/ndvi_map.py
Out: examples/figures/ndvi_map.png
"""

import gma
import matplotlib
matplotlib.use('Agg')
import numpy as np
from gma import gio, rsvi, sample_data as sd
from gma.carto import inres
from gma.carto.plot import MapFrame

# Step 1 - open the 8-band surface reflectance stack
ms = gio.open_raster(sd.path('ms'))
bands = ms.to_numpy()
print('bands', bands.shape, 'crs', ms.crs.name if ms.crs else None)

# Step 2 - band 4 is red, band 5 is near-infrared
red, nir = bands[3], bands[4]
ndvi = rsvi.index.NDVI(red, nir)

# Step 3 - keep the georeference, replace the pixel values
ds = gio.Dataset(data=ndvi, crs=ms.crs, geo_transform=ms.geo_transform,
                 nodata=-9999)

# Step 4 - draw the index with the same frame settings as other maps
compass = inres.Composs.Dial(size=9)
bar = inres.ScaleBar.Alternating(length=0.26, divisions=2, decimals=0,
                                 unit='m', size=9)

mf = MapFrame(bounds=[93.962, 39.462, 94.048, 39.548])
pr = mf.add_raster(ds, cmap='YlGn')
pr.add_legend(loc=(0.72, 0.10), xsize=0.035, ysize=0.34, title='NDVI')
mf.add_appearance(compass, loc=(0.06, 0.78), size=0.065)
mf.add_appearance(bar, loc=(0.05, 0.06))

fig = mf.ax.figure
fig.set_size_inches(10, 6.2)
fig.savefig(r'examples/figures/ndvi_map.png', dpi=150,
            bbox_inches='tight', pad_inches=0.06)
valid = ndvi[ndvi > -9999]
print('NDVI', round(float(valid.min()), 3), round(float(valid.max()), 3),
      round(float(valid.mean()), 3))
```

## Steps

- `ms.to_numpy()` returns the stack as `(band, row, col)`, so band 4 is index 3 and band 5 is index 4.
- `rsvi.index.NDVI(red, nir)` returns a plain array; pixels with a zero denominator are set to -9999.
- `gio.Dataset(data = ndvi, crs = ms.crs, geo_transform = ms.geo_transform, nodata = -9999)` keeps the georeference.
- The frame needs a geographic extent, because a whole-world frame cannot be reprojected into a UTM zone.
- `add_legend` takes the colour bar title, and the remaining decorations are the compass and the scale bar.

## Run it

```bash
python examples/ndvi_map.py
```

## Related

[MapFrame](/docs/UserGuide/carto/MapFrame.html) · [Composs](/docs/UserGuide/carto/appearance/Composs.html) · [ScaleBar](/docs/UserGuide/carto/appearance/ScaleBar.html) · [StyleLab](/docs/Example/style_lab.html)
