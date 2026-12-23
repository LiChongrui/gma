---
title: "Two layers rebuilt"
date: 2026-12-23
---

The reflectance stack warped onto the local Albers grid at 250 m cells, the fourteen counties appended under the prefecture outline, and both results measured on the spot: 15 features out of 1 + 14, square cells to the last digit. Nothing is written to disk.

## Output

```text
warped     (3, 732, 779), cell 250 m, sheet 195 x 183 km, Albers_Conic_Equal_Area
merged     15 features, 34 fields, WGS 84
features   1 + 14 = 15, same as the parts True
square     250.0 x 250.0 m, difference 0.0e+00 m
```

## Data

MYD09A1 2022 8-day reflectance stack, Luoyang prefecture and county outlines. Prepared by `examples/prepare_data.py`; the script reads the prepared files, not the original sources.

## Script

```python
"""Two layers rebuilt in memory: a raster onto another grid, two vectors joined.

`etools` is the half of the package that never opens a figure. The reflectance
band is warped onto the Albers grid the map cases are drawn in, the county
layer is appended under the prefecture outline, and every result is measured
on the spot. No output path is given, so both results stay in the GDAL memory
workspace and the script leaves the folder as it found it.
"""

from gma import gio, etools, crs
import numpy as np

# 0. The grid to warp onto: the local Albers of the map cases
albers = crs.ProjMethods.AlbersConicEqualArea(longitude_of_center = 112,
                                             standard_parallel_1 = 33,
                                             standard_parallel_2 = 35)
grid = crs.ProjectedCoordinateSystem(proj_method = albers)

# 1. Warp: 500 m cells in degrees onto 250 m cells in metres
warped = etools.translate('examples/data/modis_red_raw.tif',
                          dst_crs = grid, xy_res = [250, 250])
left, bottom, right, top = warped.bounds
print(f'warped     {warped.shape}, cell {warped.resolution[0]:.0f} m, '
      f'sheet {(right - left) / 1000:.0f} x {(top - bottom) / 1000:.0f} km, '
      f'{warped.crs.proj_method}')

# 2. Merge: the fourteen counties appended under the prefecture outline
counties = gio.open_vector('examples/data/luoyang_counties.gpkg')
merged = etools.merge(['examples/data/luoyang.gpkg',
                       'examples/data/luoyang_counties.gpkg'], None)
print(f'merged     {len(merged)} features, {len(merged.ftypes)} fields, '
      f'{merged.crs.name}')

# 3. The two vector counts add up, and no feature was dropped on the way
print(f'features   1 + {len(counties)} = {len(merged)}, '
      f'same as the parts {len(merged) == len(counties) + 1}')

# 4. The cells of the warped sheet are square: the warp did not stretch the grid
step_y, step_x = warped.resolution
print(f'square     {step_x:.1f} x {step_y:.1f} m, '
      f'difference {abs(step_x - step_y):.1e} m')
```

## Run it

```bash
python examples/file_surgery.py
```

## Related

[`etools` guide](/docs/UserGuide/etools/) · [Style lab](/docs/Example/style_lab.html)
