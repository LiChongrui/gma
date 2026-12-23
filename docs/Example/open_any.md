---
title: "One call for any file"
date: 2026-12-23
---

The same call opens the vector file, the raster and the table, and the driver it reports back says which one was read. Then the raster leaves as xarray and returns with its corners still in place to 1e-12 m. Printed, not drawn.

## Output

```text
luoyang.gpkg          GPKG - Vector     layers 1  datasets []
modis_red_raw.tif     GTiff - Raster    layers 0  datasets ['modis_red_raw']
luoyang_climate.csv   CSV - Vector      layers 1  datasets []
boundary   1 feature, 5 fields, WGS 84
red stack  (3, 197, 251), Float32, cell 0.0084 deg
round trip same values True, corner drift 1.3e-12 m
```

## Data

Luoyang prefecture outline, MYD09A1 2022 8-day reflectance stack, MERRA-2 monthly temperature. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""One call for every file, and one round trip through xarray.

`gio.open_file` does not care whether the path is a vector file, a raster or a
table: it always hands back a GeoDatabase, and the driver it reports says what
was read. From there the layer, the dataset or the table come out one call
away, and a raster can leave as an xarray and come back without losing a
number.
"""

from gma import gio
import numpy as np

# 0. The same call on three files, and the driver each one reports
sources = ['examples/data/luoyang.gpkg',
           'examples/data/modis_red_raw.tif',
           'examples/data/luoyang_climate.csv']
for src in sources:
    db = gio.open_file(src)
    name = src.split('/')[-1]
    driver = str(db.driver)
    print(f'{name:<22}{driver:<18}layers {db.layer_count}  '
          f'datasets {db.dataset_names}')

# 1. A vector file: one layer of one feature, five fields wide
border = gio.open_file('examples/data/luoyang.gpkg').get_layer(0)
print(f'boundary   {len(border)} feature, {len(border.ftypes)} fields, '
      f'{border.crs.name}')

# 2. A raster file: three bands of eight-day reflectance, 500 m cells
stack = gio.open_file('examples/data/modis_red_raw.tif').get_dataset('modis_red_raw')
print(f'red stack  {stack.shape}, {stack.dtype}, cell {stack.resolution[0]:.4f} deg')

# 3. Out to xarray and back: the grid and the numbers survive the trip
cube = stack.to_xarray()
back = gio.read_xarray(cube)
step = np.abs(np.asarray(stack.bounds) - np.asarray(back.bounds)).max()
print(f'round trip same values {np.array_equal(stack.to_numpy(), back.to_numpy())}, '
      f'corner drift {step:.1e} m')
```

## Run it

```bash
python examples/open_any.py
```

## Related

[`gio` guide](/docs/UserGuide/gio/) · [Style lab](/docs/Example/style_lab.html)
