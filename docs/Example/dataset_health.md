---
title: "Dataset health check"
date: 2026-12-22
---

Open a DEM and a reflectance stack, read dtype, CRS, transform and nodata before any work starts.

<img src="/example/dataset_health.png" alt="Dataset health check"
     style="width:100%;border:1px solid #E3E6EC;border-radius:8px;">

## Data

ALOS 12.5 m DEM of Henan; MYD09A1 2022 band stack. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Open a DEM and a reflectance stack and write down what they actually are.

Every workflow starts with this check: the grid size, the pixel size, the
coordinate system, the dtype and the nodata convention decide what the next
steps may safely do. The map below is one band of the reflectance stack, drawn
in a full frame, and the report is written next to the figure so the next step
can quote it.

Run: python examples/dataset_health.py
Out: examples/figures/dataset_health.png
     examples/output/dataset_health.csv
"""

import csv
import os

from gma import gio
from gma.carto import inres
from gma.carto.plot import MapFrame

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
FIG = os.path.join(HERE, 'figures')
OUT = os.path.join(HERE, 'output')
for path in (FIG, OUT):
    os.makedirs(path, exist_ok=True)

DEM = os.path.join(DATA, 'luoyang_dem.tif')
MODIS = os.path.join(DATA, 'modis_red_raw.tif')


def report(path, scale_note=''):
    """Read one raster and return the raster with its health report lines."""
    raster = gio.open_raster(path)
    bands, rows, cols = raster.shape
    xres = raster.resolution[0]
    pixel = f'{xres:.5f} deg' if xres < 0.1 else f'{xres:.2f} m'
    dtype = getattr(raster.dtype, 'name', str(raster.dtype)).lower()
    nodata = 'none' if raster.nodata is None else raster.nodata
    first = raster.statistics['Band1']

    lines = [
        ('grid', f'{bands} x {rows:,} x {cols:,}'),
        ('pixel', f'{pixel} - {raster.crs.name}'),
        ('dtype', f'{dtype} - nodata {nodata}'),
        ('min - max', f'{first["min"]:,.0f} - {first["max"]:,.0f}'),
        ('mean +- std', f'{first["mean"]:,.0f} +- {first["std"]:,.0f}'),
    ]
    if bands > 1:
        lines.append(('bands', f'{bands} bands, band 1 listed'))
    if scale_note:
        lines.append(('scale', scale_note))
    return raster, lines


# Step 1 - the two datasets this gallery keeps coming back to
dem, dem_lines = report(DEM)
modis, modis_lines = report(MODIS, 'counts x 1e-4 = reflectance')

print('luoyang_dem.tif')
for key, value in dem_lines:
    print(f'  {key:<12}{value}')
print('modis_red_raw.tif')
for key, value in modis_lines:
    print(f'  {key:<12}{value}')

# Step 2 - keep the report as a file next to the products it guards
with open(os.path.join(OUT, 'dataset_health.csv'), 'w', newline='',
          encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['dataset', 'field', 'value'])
    for name, lines in (('luoyang_dem.tif', dem_lines),
                        ('modis_red_raw.tif', modis_lines)):
        for key, value in lines:
            writer.writerow([name, key, value])

# Step 3 - band 1 of the stack, drawn inside a complete frame
left, bottom, right, top = modis.bounds
mf = MapFrame(bounds=[left, bottom, right, top])
mf.set_border()
pr = mf.add_raster(modis, bands=1, cmap='RdYlGn')

graticule = mf.add_graticule(lon_range=[112, 113], lat_range=[34, 35])
graticule.set_ticks()
graticule.set_labels()

legend = pr.add_legend(loc=(1.05, 0.30), xsize=0.072, ysize=0.42,
                       title='Red band (counts)')
legend.set_ticks([0, 1000, 2000])
legend.ax.tick_params(labelsize=8)
legend.ax.title.set_size(9)

mf.add_appearance(inres.Composs.Arrow(), loc=(0.08, 0.78), size=0.045)
mf.add_appearance(inres.ScaleBar.Alternating(divisions=1, unit='km', size=9),
                  loc=(0.07, 0.09), size=0.233)

mf.ax.set_position([0.07, 0.06, 0.70, 0.86])
mf.ax.figure.set_size_inches(11, 7.6)
mf.ax.figure.savefig(os.path.join(FIG, 'dataset_health.png'), dpi=200,
                     bbox_inches='tight')
print('saved', os.path.join(FIG, 'dataset_health.png'))
```

## Run it

```bash
python examples/dataset_health.py
```

## Related

[`gio` guide](/docs/UserGuide/gio/) · [Style lab](/docs/Example/style_lab.html)
