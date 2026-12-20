---
title: Contents
date: 2026-12-21
---

`gma.smc` brings scattered point measurements onto a grid and reads values back out of one: interpolation from points to a 2D array, sampling a raster at point coordinates and by region, and the measurements of the points themselves.

Every interpolation takes the point coordinates, the values at those points and an extent, and returns a grid whose `data` is the 2D array; the result carries an extent and a CRS, so it can be written out or added to a map frame directly.

|Item|Type|Description|
|---|---|---|
|[smc.extraction.extract_values](/docs/UserGuide/smc/extraction/extract_values.html)|function|Extracting data from raster dataset based on point coordinates.|
|[smc.extraction.zonal_statistics](/docs/UserGuide/smc/extraction/zonal_statistics.html)|function|Statistics by region according to Features.|
|[smc.interp.nearest](/docs/UserGuide/smc/interp/nearest.html)|function|Use Nearest-neighbor method to interpolate points into a 2D array.|
|[smc.interp.idw](/docs/UserGuide/smc/interp/idw.html)|function|Use IDW method to interpolate points into a 2D array.|
|[smc.interp.rbf](/docs/UserGuide/smc/interp/rbf.html)|function|Use Radial Basis Function method to interpolate points into a 2D array.|
|[smc.interp.b_spline](/docs/UserGuide/smc/interp/b_spline.html)|function|Use B-Spline method to interpolate points into a 2D array.|
|[smc.interp.natural_neighbor](/docs/UserGuide/smc/interp/natural_neighbor.html)|function|Use Natural Neighbor method to interpolate points into a 2D array.|
|[smc.interp.kriging](/docs/UserGuide/smc/interp/kriging.html)|function|Use Ordinary Kriging or Universal Kriging method to interpolate points into a 2D array.|
|[smc.interp.trend](/docs/UserGuide/smc/interp/trend.html)|function|Use Trend method (Global Polynomial Interpolation) to interpolate points into a 2D array.|
|[smc.interp.anusplin](/docs/UserGuide/smc/interp/anusplin.html)|function|Use ANUSPLIN thin plate spline method to interpolate points into a 2D array.|
|[smc.query.calculate_area](/docs/UserGuide/smc/query/calculate_area.html)|function|Calculate the area of the polygon formed by the input multipoints.|
|[smc.query.calculate_distance](/docs/UserGuide/smc/query/calculate_distance.html)|function|Calculate the distance between two or more input points.|
|[smc.query.coord_transform](/docs/UserGuide/smc/query/coord_transform.html)|function|Transform the coordinates of the input point to the coordinates of the target coordinate system.|

## Example

```python
from gma import gio, sample_data
from gma.smc import extraction, interp

sites = sample_data.get('sites')
pts = list(zip(sites.data['x'], sites.data['y']))
grid = interp.idw(pts, list(sites.data['pr']),
                  bounds = (584000, 4371000, 588000, 4374600),
                  resolution = 50, crs = 'EPSG:32646')
print(grid.data.shape)

ds = gio.open_raster(sample_data.path('dem'))
print(extraction.extract_values([[586000, 4373000]], ds))
```

```text
(72, 80)
        X        Y       Band_1
0  586000  4373000  1408.800049
```
